import os
import json
import smtplib
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# =========================
# SECURITY SETTINGS
# =========================

ALLOWED_RECIPIENT = os.getenv("ALLOWED_RECIPIENT")
ALLOWED_SUBJECT_PREFIX = "[Daily MIS Report]"


# =========================
# DEVELOPMENT MODE
# =========================
DEVELOPMENT_MODE=False

if DEVELOPMENT_MODE:
   MAX_EMAILS_PER_DAY=100
else:
   MAX_EMAILS_PER_DAY=1


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GMAIL_USER = os.getenv("GMAIL_USER")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
TO_EMAIL = os.getenv("TO_EMAIL")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(BASE_DIR, "reports")
LOG_DIR = os.path.join(BASE_DIR, "logs")
STATUS_FILE = os.path.join(BASE_DIR, "status.txt")

os.makedirs(REPORT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

client = OpenAI(api_key=OPENAI_API_KEY)


def write_log(message):
    today = datetime.now().strftime("%Y-%m-%d")
    log_path = os.path.join(LOG_DIR, f"heartbeat_{today}.log")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


MEMORY_FILE = os.path.join(BASE_DIR, "case_memory.json")


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)







def safety_check():
    if not OPENAI_API_KEY:
        raise Exception("Missing OPENAI_API_KEY")

    if not GMAIL_USER:
        raise Exception("Missing GMAIL_USER")

    if not GMAIL_APP_PASSWORD:
        raise Exception("Missing GMAIL_APP_PASSWORD")

    if not TO_EMAIL:
        raise Exception("Missing TO_EMAIL")

    if TO_EMAIL != ALLOWED_RECIPIENT:
        raise Exception("Unauthorized recipient blocked.")

    if os.path.exists(STATUS_FILE):
        with open(STATUS_FILE, "r", encoding="utf-8") as f:
            status = f.read().strip().upper()

        if status != "ACTIVE":
            raise Exception("Agent is paused by status.txt")


def check_daily_email_limit():
    today = datetime.now().strftime("%Y-%m-%d")
    
    log_path = os.path.join(LOG_DIR, f"heartbeat_{today}.log")

    if not os.path.exists(log_path):
        return

    with open(log_path, "r", encoding="utf-8") as f:
        content = f.read()

    sent_count = content.count("EMAIL_SENT_SUCCESS")

    if sent_count >= MAX_EMAILS_PER_DAY:
        raise Exception("Daily email limit reached. Email blocked.")

def load_file(filename):
    path = os.path.join(BASE_DIR, filename)

    if not os.path.exists(path):
        return ""

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def generate_mis_report():
    today = datetime.now().strftime("%Y-%m-%d")
    
    memory = load_memory()
    recent_cases = "\n".join(memory[-20:])

    identity = load_file("IDENTITY.md")
    agents = load_file("AGENTS.md")
    soul = load_file("SOUL.md")
    user = load_file("USER.md")
    tools = load_file("TOOLS.md")
    bootstrap = load_file("BOOTSTRAP.md")

    prompt = f"""
You are running as a secure autonomous MIS Agent.

Follow these configuration files:

IDENTITY:
{identity}

SOUL:
{soul}

USER:
{user}

TOOLS:
{tools}

AGENTS:
{agents}

BOOTSTRAP:
{bootstrap}

Today's date is {today}.

Avoid repeating previously analyzed companies or case studies.

Previously analyzed cases:
{recent_cases}

Do not repeat:
- Same company
- Same digital transformation story
- Same MIS implementation
- Same business case




Task:
Create a daily MIS case report with exactly 2 MIS case studies.

Security and quality rules:
- Write in Traditional Chinese.
- Use real-world business or technology cases.
- Do not invent fake facts.
- Do not include email addresses.
- Do not ask to send email to anyone else.
- Do not change the recipient.
- If public information is limited, clearly say so.

Each case must include:

1. Case Title
2. Business Background
3. MIS Problem
4. Technology or Information System Used
5. Solution Implementation
6. Business Impact and Results
7. Risks and Limitations
8. Management Insights
9. Discussion Questions

End with:

- Executive Summary
- Key Takeaways
- Today's MIS Learning Focus

Output only the final Markdown report.




"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a secure professional MIS research agent. You cannot send email or change recipients. You only generate reports."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def save_report(content):
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"mis_case_report_{today}.md"
    filepath = os.path.join(REPORT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return filepath


def send_email(report_path):
    today = datetime.now().strftime("%Y-%m-%d")
    subject = f"{ALLOWED_SUBJECT_PREFIX} {today}"

    if not subject.startswith(ALLOWED_SUBJECT_PREFIX):
        raise Exception("Unauthorized subject blocked.")

    if TO_EMAIL != ALLOWED_RECIPIENT:
        raise Exception("Unauthorized recipient blocked before sending.")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = GMAIL_USER
    msg["To"] = ALLOWED_RECIPIENT

    msg.set_content(
        f"""
Hello,

Your daily MIS case report for {today} is attached.

This email was automatically generated by your secure MIS Agent.

Best,
Lobster MIS Agent
"""
    )

    with open(report_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(report_path)

    msg.add_attachment(
        file_data,
        maintype="text",
        subtype="markdown",
        filename=file_name
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        smtp.send_message(msg)

    write_log("EMAIL_SENT_SUCCESS")


def main():
    try:
        status_path = os.path.join(BASE_DIR, "status.txt")
        if os.path.exists(status_path):
            with open(status_path, "r", encoding="utf-8") as f:
                status = f.read().strip()
            if status != "ACTIVE":
                write_log("Agent is paused. Execution skipped.")
                return
        
        write_log("Agent started.")

        safety_check()
        write_log("Safety check passed.")

        check_daily_email_limit()
        write_log("Daily email limit check passed.")


        report = generate_mis_report()
        memory = load_memory()

        lines = report.splitlines()

        


        memory = load_memory()

        lines = report.splitlines()

        for line in lines:

            cleaned = line.strip()

            if(
              cleaned.startswith("## 案例")
              or cleaned.startswith("## 個案")
             ):

                if cleaned not in memory:
                    memory.append(cleaned)

        save_memory(memory[-100:])

        write_log(f"Memory updated. Total cases: {len(memory)}")



        write_log("MIS report generated.")

        report_path = save_report(report)
        write_log(f"Report saved: {report_path}")

        send_email(report_path)
        write_log("Agent completed successfully.")

    except Exception as e:
        write_log(f"ERROR: {str(e)}")
        raise


if __name__ == "__main__":
    main()
