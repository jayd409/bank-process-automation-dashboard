import pandas as pd

def summarize(df):
    """Compute key metrics from ticket DataFrame"""

    sla_rate = df['sla_met'].mean()
    avg_hours = df['hours'].mean()
    esc_rate = df['escalated'].mean()
    esc_count = df['escalated'].sum()

    # By department
    by_dept = df.groupby('department').agg({
        'ticket_id': 'count',
        'sla_met': 'mean',
        'hours': 'mean'
    }).rename(columns={'ticket_id': 'tickets', 'sla_met': 'sla_rate', 'hours': 'avg_hours'}).reset_index()
    by_dept.columns = ['dept', 'tickets', 'sla_rate', 'avg_hours']

    # By priority
    by_priority = df.groupby('priority').agg({
        'ticket_id': 'count',
        'sla_met': 'mean',
        'hours': 'mean'
    }).rename(columns={'ticket_id': 'tickets', 'sla_met': 'sla_rate', 'hours': 'avg_hours'}).reset_index()
    by_priority.columns = ['priority', 'tickets', 'sla_rate', 'avg_hours']

    # Monthly
    monthly = df.groupby('month').agg({
        'ticket_id': 'count',
        'sla_met': 'mean'
    }).rename(columns={'ticket_id': 'tickets', 'sla_met': 'sla_rate'}).reset_index()

    # Top agents
    top_agents = df.groupby('agent').agg({
        'ticket_id': 'count',
        'satisfaction': 'mean'
    }).rename(columns={'ticket_id': 'tickets'}).reset_index()
    top_agents = top_agents.nlargest(10, 'tickets')

    return {
        'sla_rate': sla_rate,
        'avg_hours': avg_hours,
        'esc_rate': esc_rate,
        'esc_count': esc_count,
        'by_dept': by_dept,
        'by_priority': by_priority,
        'monthly': monthly,
        'top_agents': top_agents
    }
