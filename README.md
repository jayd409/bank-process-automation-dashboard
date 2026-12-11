# Bank Process Automation Dashboard

A look inside a bank's service queue. The project tracks which departments and ticket types keep missing their service targets and where escalations pile up, which points straight at the processes worth automating first.

**Live case study:** https://jayd409.github.io/projects/bank-process-automation-dashboard/

## Business question
Which ticket categories, priorities and departments miss service-level targets, and where would automation help most?

## Approach
- Generates a year of banking operations tickets (KYC updates, AML alerts, disputes, wire issues and more).
- Measures SLA compliance, resolution time and escalations by category, priority and department.
- Stores tickets in SQLite and answers each question with a SQL query.

## Key results
- 8,000 tickets with an overall SLA rate of 97.9% and an average wait of 28.0 hours.
- Critical tickets are the weak spot: 93.3% SLA compliance and 31 of the 38 escalations.
- Loan Application (97.3%) and Wire Transfer Issue (97.6%) have the lowest category SLA rates.
- Risk & Compliance resolves fastest (27.1 hours on average).

## Data
Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/bank-process-automation-dashboard.git
cd bank-process-automation-dashboard
pip install -r requirements.txt
python main.py
```

Then open `outputs/dashboard.html` in a browser.

## Outputs
- `outputs/dashboard.html`
- `outputs/data.db` (SQLite database)

## Project structure
```
.gitignore
main.py
requirements.txt
src/banking_charts.py
src/banking_data.py
src/database.py
src/metrics.py
src/utils.py
```

## Tech stack
Python, pandas, NumPy, SQLite, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
