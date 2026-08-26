import requests
import os
from dotenv import load_dotenv

load_dotenv()
WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def send_alert(message):
    payload = {"text": message}
    requests.post(WEBHOOK_URL, json=payload)

def check_and_alert(vda_results, log_results):
    alerts = []

    # Check for unreachable VDAs
    for vda, status in vda_results.items():
        if status == "Unreachable":
            alerts.append(f"❌ VDA DOWN: {vda} is unreachable")

    # Check for high error counts
    for file, count in log_results.items():
        if count >= 3:
            alerts.append(f"⚠️ HIGH ERRORS: {file} has {count} errors")

    # Only send Slack message if there are alerts
    if alerts:
        message = "*🚨 Citrix Health Alert*\n" + "\n".join(alerts)
        send_alert(message)
        print("Alert sent to Slack.")
    else:
        print("All systems healthy. No alert sent.")



