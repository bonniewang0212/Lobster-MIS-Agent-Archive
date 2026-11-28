HEARTBEAT.md
AGENT HEARTBEAT SYSTEM

The heartbeat system tracks:

    Daily execution status

    Last successful run

    Last email delivery

    Error logs

    Runtime performance

DAILY HEARTBEAT FORMAT

Example:

Date: 2026-05-29
Execution Status: SUCCESS
Cases Generated: 2
Email Delivered: YES
Runtime: 4m 12s
FAILURE FORMAT

Example:

Date: 2026-05-29
Execution Status: FAILED
Failure Reason: Gmail SMTP authentication failed
Retry Attempted: YES
LOGGING RULES

All execution logs should be stored in:

/logs/

Daily logs format:

heartbeat_YYYY-MM-DD.log
AGENT HEALTH GOAL

The agent should maintain:

    Stable execution

    Reliable email delivery

    Consistent report quality

    Minimal runtime errors
