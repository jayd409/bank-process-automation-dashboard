import matplotlib.pyplot as plt
import seaborn as sns
from utils import make_html

def build_dashboard(df, stats):
    charts = []

    # 1. Monthly SLA rate
    fig, ax = plt.subplots(figsize=(8, 4))
    monthly = stats['monthly'].sort_values('month')
    ax.plot(monthly['month'], monthly['sla_rate'] * 100, marker='o', linewidth=2, color='#3b82f6')
    ax.fill_between(monthly['month'], monthly['sla_rate'] * 100, alpha=0.2, color='#3b82f6')
    ax.set_xlabel('Month')
    ax.set_ylabel('SLA Rate (%)')
    ax.set_title('Monthly SLA Compliance')
    ax.set_ylim([0, 105])
    charts.append(('Monthly SLA Rate', fig))

    # 2. SLA by department
    fig, ax = plt.subplots(figsize=(8, 5))
    dept_data = stats['by_dept'].sort_values('sla_rate')
    colors = ['#ef4444' if x < 0.8 else '#3b82f6' for x in dept_data['sla_rate']]
    ax.barh(dept_data['dept'], dept_data['sla_rate'] * 100, color=colors)
    ax.set_xlabel('SLA Rate (%)')
    ax.set_title('SLA Compliance by Department')
    ax.set_xlim([0, 105])
    charts.append(('SLA by Department', fig))

    # 3. Avg hours by category
    fig, ax = plt.subplots(figsize=(8, 4))
    cat_hours = df.groupby('category')['hours'].mean().sort_values(ascending=False)
    ax.bar(cat_hours.index, cat_hours.values, color='#8b5cf6')
    ax.set_ylabel('Avg Hours')
    ax.set_title('Average Resolution Hours by Category')
    charts.append(('Resolution Hours by Category', fig))

    # 4. Agent satisfaction scatter
    fig, ax = plt.subplots(figsize=(8, 4))
    agents = stats['top_agents']
    ax.scatter(agents['tickets'], agents['satisfaction'], s=100, alpha=0.6, color='#10b981')
    ax.set_xlabel('Tickets Resolved')
    ax.set_ylabel('Avg Satisfaction')
    ax.set_title('Agent Performance')
    charts.append(('Agent Satisfaction', fig))

    # 5. Priority distribution (pie)
    fig, ax = plt.subplots(figsize=(6, 6))
    priority_counts = df['priority'].value_counts()
    ax.pie(priority_counts.values, labels=priority_counts.index, autopct='%1.0f%%', colors=['#ef4444', '#f59e0b', '#3b82f6', '#10b981'])
    ax.set_title('Ticket Distribution by Priority')
    charts.append(('Priority Distribution', fig))

    # 6. Ticket volume by month
    fig, ax = plt.subplots(figsize=(8, 4))
    monthly_sorted = stats['monthly'].sort_values('month')
    ax.bar(monthly_sorted['month'], monthly_sorted['tickets'], color='#06b6d4', alpha=0.7)
    ax.set_xlabel('Month')
    ax.set_ylabel('Number of Tickets')
    ax.set_title('Ticket Volume by Month')
    charts.append(('Monthly Volume', fig))

    kpis = [
        ('Total Tickets', f"{len(df):,}"),
        ('SLA Rate', f"{stats['sla_rate']:.1%}"),
        ('Avg Wait (hrs)', f"{stats['avg_hours']:.1f}"),
        ('Escalations', f"{stats['esc_count']}")
    ]

    html = make_html(charts, 'Banking Operations Dashboard', kpis)
    with open('outputs/dashboard.html', 'w') as f:
        f.write(html)
