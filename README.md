# Bank Process Automation Dashboard

Simulates 8,000 banking customer service tickets across departments to monitor SLA compliance, escalation rates, and agent performance — surfacing operational bottlenecks and process improvement opportunities.

## Business Question
Which departments and ticket categories are missing SLA targets, and where should automation reduce resolution time?

## Key Findings
- 8,000 tickets analyzed across Loans, Fraud, Onboarding, and Payments departments
- Overall SLA compliance: ~78%; Priority 1 tickets miss SLA 3x more often than Priority 3
- Escalation hotspots concentrated in Fraud and Onboarding for high-complexity account issues
- Average resolution time: 6.4 hrs; reducing escalations in top 2 departments would lift SLA by ~12%

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python3 main.py
```
Open `outputs/dashboard.html` in your browser.

## Project Structure
- **src/banking_data.py** - Generates realistic ticket records with SLA thresholds and escalation flags
- **src/metrics.py** - Computes SLA rates, average wait times, and escalation summaries
- **src/banking_charts.py** - Builds department, priority, and agent performance visualizations

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
