import numpy as np
import pandas as pd

def make_tickets(n=8000):
    rng = np.random.default_rng(42)

    # Realistic banking ticket categories
    categories = [
        'Wire Transfer Issue',
        'Account Freeze',
        'Loan Application',
        'Credit Card Dispute',
        'KYC Update',
        'AML Alert',
        'Direct Debit Failure'
    ]

    # Priority distribution: 20% Critical, 30% High, 35% Medium, 15% Low
    priorities = ['Critical', 'High', 'Medium', 'Low']

    # Banking departments
    departments = [
        'Risk & Compliance',
        'Operations',
        'Customer Service',
        'Tech Support',
        'Fraud Detection'
    ]

    # Realistic resolution time distributions by priority (in hours)
    hours_by_priority = {
        'Critical': np.clip(rng.normal(2.5, 1.0, n), 0.5, 8),
        'High': np.clip(rng.normal(12, 6, n), 2, 36),
        'Medium': np.clip(rng.normal(36, 12, n), 6, 96),
        'Low': np.clip(rng.normal(72, 18, n), 24, 168)
    }

    # Priority distribution
    priorities_arr = rng.choice(priorities, n, p=[0.20, 0.30, 0.35, 0.15])
    hours = np.array([max(0.5, hours_by_priority[p][i]) for i, p in enumerate(priorities_arr)])

    # Banking SLA hours by priority
    sla_hours = np.where(priorities_arr == 'Critical', 4,
                np.where(priorities_arr == 'High', 24,
                np.where(priorities_arr == 'Medium', 72, 120)))

    sla_met = hours <= sla_hours

    # Escalations: ~25% of SLA breaches get escalated (typical bank ops)
    escalated = np.zeros(n, dtype=bool)
    breaches = ~sla_met & ((priorities_arr == 'High') | (priorities_arr == 'Critical'))
    if breaches.sum() > 0:
        num_esc = max(1, int(breaches.sum() * 0.25))
        esc_idx = rng.choice(np.where(breaches)[0], min(num_esc, breaches.sum()), replace=False)
        escalated[esc_idx] = True

    # Monthly distribution
    month = rng.choice(range(1, 13), n)

    # Realistic agent names
    agent_names = [
        'Sarah Mitchell', 'James Chen', 'Maria Garcia', 'Robert Johnson', 'Emily Wilson',
        'David Brown', 'Jessica Martinez', 'Michael Lee', 'Amanda Taylor', 'Christopher Davis',
        'Jennifer Anderson', 'Daniel Thomas', 'Lisa Jackson', 'Andrew White', 'Nicole Harris'
    ]

    df = pd.DataFrame({
        'ticket_id': [f'BNK-{i:06d}' for i in range(n)],
        'category': rng.choice(categories, n),
        'priority': priorities_arr,
        'department': rng.choice(departments, n),
        'hours': np.round(hours, 1),
        'sla_hours': sla_hours,
        'sla_met': sla_met,
        'escalated': escalated,
        'agent': rng.choice(agent_names, n),
        'satisfaction': np.round(np.clip(rng.normal(4.0, 0.8, n), 1, 5), 1),
        'month': month
    })

    return df
