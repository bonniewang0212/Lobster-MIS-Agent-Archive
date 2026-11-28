import sys
import os
import subprocess
from pathlib import Path
from dotenv import load_dotenv
from telegram import Update
from datetime import datetime
from telegram.ext import Application, CommandHandler, ContextTypes

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
STATUS_FILE = BASE_DIR / "status.txt"
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def is_allowed(update: Update) -> bool:
    if not ALLOWED_CHAT_ID or not update.effective_chat:
        return False
    return str(update.effective_chat.id) == str(ALLOWED_CHAT_ID)


def read_status():
    if not STATUS_FILE.exists():
        STATUS_FILE.write_text("ACTIVE", encoding="utf-8")
    return STATUS_FILE.read_text(encoding="utf-8").strip()


def write_status(value):
    STATUS_FILE.write_text(value, encoding="utf-8")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    await update.message.reply_text(
        "🦞 Lobster MIS Agent is online.\n\n"
        "Commands:\n"
        "/status - Check agent status\n"
        "/report - Generate today's MIS report now\n"
        "/today - Send today's MIS report to Telegram\n"
        "/pause - Pause daily task\n"
        "/resume - Resume daily task\n"
        "/logs - Show latest logs"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    current_status = read_status()

    reports = sorted(REPORT_DIR.glob("*.md"), reverse=True)
    latest_report = reports[0].name if reports else "No report yet"

    logs = sorted(LOG_DIR.glob("*.log"), reverse=True)
    latest_log = logs[0].name if logs else "No log yet"

    await update.message.reply_text(
        f"🦞 Lobster MIS Agent Status\n\n"
        f"Status: {current_status}\n"
        f"Latest report: {latest_report}\n"
        f"Latest log: {latest_log}"
    )


async def pause(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    write_status("PAUSED")
    await update.message.reply_text("⏸ Lobster MIS Agent paused.")


async def resume(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    write_status("ACTIVE")
    await update.message.reply_text("▶️ Lobster MIS Agent resumed.")


async def logs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    log_files = sorted(LOG_DIR.glob("*.log"), reverse=True)

    if not log_files:
        await update.message.reply_text("No logs found yet.")
        return

    latest_log = log_files[0]
    content = latest_log.read_text(encoding="utf-8")

    last_lines = "\n".join(content.splitlines()[-10:])

    await update.message.reply_text(
        f"📋 Latest log: {latest_log.name}\n\n{last_lines}"
    )


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    if read_status() != "ACTIVE":
        await update.message.reply_text("⚠️ Agent is PAUSED. Use /resume first.")
        return

    await update.message.reply_text("🦞 Generating today's MIS report now...")

    try:
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            timeout=300
        )

        if result.returncode == 0:
            await update.message.reply_text(
                "✅ MIS report generated and email sent successfully."
            )
        else:
            await update.message.reply_text(
                f"❌ Report generation failed.\n\n{result.stderr[-1000:]}"
            )

    except subprocess.TimeoutExpired:
        await update.message.reply_text("❌ Report generation timed out.")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")



async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_allowed(update):
        return

    today_str = datetime.now().strftime("%Y-%m-%d")
    report_path = REPORT_DIR / f"mis_case_report_{today_str}.md"

    if not report_path.exists():
        await update.message.reply_text(
            f"⚠️ No MIS report found for today: {today_str}\n"
            "You can use /report to generate it now."
        )
        return

    content = report_path.read_text(encoding="utf-8")

    if len(content) <= 3500:
        await update.message.reply_text(
            f"📄 Today's MIS Report ({today_str})\n\n{content}"
        )
    else:
        await update.message.reply_text(
            f"📄 Today's MIS report is too long, sending it as a file."
        )
        await update.message.reply_document(
            document=open(report_path, "rb"),
            filename=report_path.name
        )



def main():
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing in .env")

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("report", report))
    app.add_handler(CommandHandler("pause", pause))
    app.add_handler(CommandHandler("resume", resume))
    app.add_handler(CommandHandler("logs", logs))
    app.add_handler(CommandHandler("today", today))

    print("Lobster Telegram Control Center is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
