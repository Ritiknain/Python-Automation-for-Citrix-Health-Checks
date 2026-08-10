import sqlite3

conn = sqlite3.connect("health.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT vda_name, 
           COUNT(*) as total_checks,
           SUM(CASE WHEN status = 'Unreachable' THEN 1 ELSE 0 END) as times_down
    FROM health_checks
    GROUP BY vda_name
""")

rows = cursor.fetchall()

print("=== VDA Uptime Report ===")
for row in rows:
    print(f"{row[0]:15} | Total checks: {row[1]} | Times down: {row[2]}")

conn.close()