# Citrix Health Automation

A Python-based automation project for performing basic Citrix environment health checks.

The project checks VDA connectivity, scans log files for errors, stores VDA health-check results in a SQLite database, generates a simple historical uptime report, and sends real-time Slack alerts when issues are detected.

## Features

* Ping VDA servers and check connectivity
* Scan `.log` files automatically
* Count `ERROR` entries in log files
* Identify the log file with the highest number of errors
* Store VDA health-check results in SQLite
* Track historical VDA availability
* Generate a VDA uptime history report
* Send real-time Slack alerts when a VDA is down or error counts are high

## Project Structure

```text
Citrix-health-automation/
│
├── health_monitor.py
├── check_history.py
├── slack_alerts.py
├── health.db
├── .env
├── .gitignore
├── README.md
│
└── logs/
    ├── broker.log
    ├── citrix.log
    └── vda.log
```

## How It Works

### 1. Health Monitoring

`health_monitor.py` performs the main health checks.

```text
VDA List
   ↓
Ping VDAs
   ↓
Online / Unreachable
   ↓
Store results in SQLite
   ↓
Scan log files
   ↓
Count ERROR entries
   ↓
Generate health report
   ↓
Check thresholds → Send Slack alert if needed
```

### 2. Health Check History

The VDA health-check results are stored in a SQLite database.

Each health check records:

* VDA name
* Health status
* Time of the check

The database contains a `health_checks` table with the following fields:

```text
id
run_time
vda_name
status
```

### 3. Uptime History Report

`check_history.py` reads the stored health-check data from SQLite and generates a simple historical report.

Example:

```text
=== VDA Uptime Report ===

VDA01           | Total checks: 2 | Times down: 2
VDA02           | Total checks: 2 | Times down: 2
VDA03           | Total checks: 1 | Times down: 1
```

This helps identify VDAs that have been unreachable during previous health checks.

### 4. Slack Alerting

`slack_alerts.py` sends a real-time alert to a Slack channel via an incoming webhook whenever:

* A VDA is unreachable, or
* A log file has 3 or more errors

The webhook URL is stored in a `.env` file (excluded from version control) and loaded using `python-dotenv`, so no credentials are hardcoded or pushed to GitHub.

## Example Health Report

```text
=== Citrix health check ===

Ping Status of VDAs:

VDA01           — Unreachable
VDA02           — Unreachable
VDA03           — Online

=== Log Error Report ===

broker.log      - 2 ERRORS
citrix.log      - 5 ERRORS
vda.log         - 1 ERROR

Worst file: citrix.log with 5 errors

Alert sent to Slack.
```

## How to Run

### Run the Health Monitor

```bash
python health_monitor.py
```

This will:

1. Check VDA connectivity
2. Scan the log files
3. Count errors
4. Save VDA health results to SQLite
5. Display the health report
6. Send a Slack alert if a VDA is down or errors are high

### Check VDA History

After running the health monitor, run:

```bash
python check_history.py
```

This reads the stored SQLite data and displays the total number of checks and the number of times each VDA was unreachable.

## Setup

Create a `.env` file in the project root with your Slack webhook URL:

```text
SLACK_WEBHOOK_URL=your_webhook_url_here
```

Install dependencies:

```bash
pip install requests python-dotenv
```

## Technologies Used

* Python
* SQLite
* `requests`
* `python-dotenv`
* `os`
* `subprocess`
* `datetime`

## Database

The project uses a SQLite database named:

```text
health.db
```

The database stores the results of each VDA health check.

Example:

```text
health_checks
-----------------------------------------
id | run_time | vda_name | status
-----------------------------------------
1  | ...      | VDA01    | Unreachable
2  | ...      | VDA02    | Unreachable
3  | ...      | VDA03    | Online
```

## Current Status

* [x] VDA connectivity check
* [x] Log file scanning
* [x] Error counting
* [x] SQLite health-check history
* [x] VDA uptime history report
* [x] Slack alerts

## Roadmap

* [ ] PowerShell Citrix SDK integration
* [ ] Automated scheduled health checks
* [ ] CSV reporting
* [ ] Historical health dashboard
* [ ] Automated error diagnosis

## Note

This project currently uses sample VDA names and sample log files for demonstration and learning purposes.

The goal is to gradually extend the project toward real-world Citrix infrastructure monitoring and automation.

## Author

**Ritik Nain**

GitHub: https://github.com/Ritiknain

LinkedIn: https://www.linkedin.com/in/ritik-nain/