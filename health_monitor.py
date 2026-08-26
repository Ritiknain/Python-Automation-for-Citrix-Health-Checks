import os
import subprocess
from datetime import datetime
import sqlite3
from slack_alerts import check_and_alert

def init_db():
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_time TEXT,
            vda_name TEXT,
            status TEXT
        )
    """)
    conn.commit()
    return conn

def save_results(conn, vda_results):
    cursor = conn.cursor()
    run_time = datetime.now().isoformat()
    for vda, status in vda_results.items():
        cursor.execute("""
            INSERT INTO health_checks (run_time, vda_name, status)
            VALUES (?, ?, ?)
        """, (run_time, vda, status))
    conn.commit()



def ping_vdas(vdas):
    results = {}
    for vda in vdas:
        result = subprocess.run(['ping', '-n', '1', vda], capture_output=True, text=True)
        results[vda] = "Online" if "Received" in result.stdout else "Unreachable"
    return results


def count_errors(filepath):
    error_count=0
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            for line in f:
                if 'ERROR' in line:
                    error_count+=1
        return error_count
    else:        
        print(f"File {filepath} not found.")
        return 0
        
def scan_logs(folder):
    error_dict={}
    for file in os.listdir(folder):
        if file.endswith(".log"):
            filepath=os.path.join(folder,file)
            count=count_errors(filepath)
            
            error_dict[file]=count
    return error_dict


def print_report(log_data,vdas):
    print("=== Citrix health check ===")

    print("\nPing Status of VDAs:")
    vda_results = ping_vdas(vdas)
    for vda, status in vda_results.items():
        print(f"{vda:15} — {status}")

    print("\n=== Log Error Report ===")
    for file, count in log_data.items():
        if count > 1:
            print(f"{file:15}   - {count} ERRORS")
        else:
            print(f"{file:15}   - {count} ERROR")
    worst = max(log_data, key=log_data.get)
    print(f"Worst file: {worst} with {log_data[worst]} errors")



vdas = ["VDA01", "VDA02", "google.com", "VDA03"]
conn = init_db()
vda_results = ping_vdas(vdas)
save_results(conn, vda_results)
log_results = scan_logs("logs")
print_report(log_results, vdas)
check_and_alert(vda_results, log_results)
conn.close()
