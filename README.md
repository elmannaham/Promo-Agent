# Promo-Agent

This repository contains the **universal-scan-agent** script, which:

- Scans the local filesystem for Hermes skills and external connectors.
- Monitors token usage (via `hermes_token.log`).
- Dynamically activates or deactivates skills/connectors based on a configurable token threshold.
- Runs automatically every 5 minutes via a scheduled cron job (`universal-scan-agent-scheduler`).

## How it works

1. **Token tracking** – The script reads the token count from `hermes_token.log`.  
2. **Threshold** – If the token count meets or exceeds the threshold (default 100), all detected skills and connectors are activated; otherwise they are deactivated.  
3. **Activation** – Activation is performed by creating a `.active` file in `hermes_active_status/`.  
4. **Deactivation** – Removing the `.active` file deactivates the component.

## Setup

1. Ensure the script is placed at `C:\Users\Di-Vibez_ent\AppData\Local\hermes\scripts\universal_scan_agent.py`.  
2. The script creates necessary directories under `~/.hermes/` if they do not exist.  
3. The cron job `universal-scan-agent-scheduler` runs the script every 5 minutes (see `cronjob_manage` configuration).

## Usage

- No manual interaction required; the job runs autonomously.  
- To adjust the token threshold, edit the `threshold` variable in `universal_scan_agent.py`.  
- To change the schedule, modify the `schedule` field in the cron job definition (accessible via `cronjob_manage`).

## License

MIT License.

---

*Created for Hermes Agent – a universal scan and auto‑activation agent.*