import sys, os
sys.path.insert(0, 'src')
os.makedirs('outputs', exist_ok=True)

from banking_data import make_tickets
from metrics import summarize
from banking_charts import build_dashboard
from database import save_to_db, query

df = make_tickets(8000)
stats = summarize(df)

print("Banking Operations Dashboard")
print(f"  Tickets     : {len(df):,}")
print(f"  SLA Rate    : {stats['sla_rate']:.1%}")
print(f"  Avg Wait    : {stats['avg_hours']:.1f} hrs")
print(f"  Escalations : {stats['esc_rate']:.1%}")

save_to_db(df, 'tickets')

print("\n--- SQL Analytics (SQLite) ---")
r1 = query("SELECT category, COUNT(*) as tickets, ROUND(AVG(CASE WHEN sla_met THEN 1.0 ELSE 0.0 END)*100,1) as sla_rate_pct, ROUND(AVG(hours),1) as avg_hours FROM tickets GROUP BY category ORDER BY tickets DESC")
print("Tickets by Category:")
print(r1.to_string(index=False))
r2 = query("SELECT priority, COUNT(*) as tickets, ROUND(AVG(CASE WHEN sla_met THEN 1.0 ELSE 0.0 END)*100,1) as sla_rate_pct, SUM(CASE WHEN escalated THEN 1 ELSE 0 END) as escalations FROM tickets GROUP BY priority ORDER BY tickets DESC")
print("\nSLA & Escalations by Priority:")
print(r2.to_string(index=False))
r3 = query("SELECT department, COUNT(*) as tickets, ROUND(AVG(hours),1) as avg_resolution_hrs FROM tickets GROUP BY department ORDER BY avg_resolution_hrs DESC")
print("\nResolution Time by Department:")
print(r3.to_string(index=False))

build_dashboard(df, stats)
print("\nDone — open outputs/dashboard.html")
