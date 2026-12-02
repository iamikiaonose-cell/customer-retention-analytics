# Customer Retention and Churn Analytics
[Open the live customer retention dashboard](https://iamikiaonose-cell.github.io/customer-retention-analytics/churn_dashboard.html)

On held-out synthetic data, the churn model identified 35 cancellations
among its top 100 customers, compared with 31 for a least-active-first rule.
Project 2 starter dataset for SQL exploration in DBeaver. All 6,000 customers and outcomes are synthetic.

Open churn.sqlite using a new SQLite connection and run analysis.sql. To rebuild the CSV and database, run python generate.py in this folder using Python 3.12. The rebuild replaces the generated table.

Each row represents one distinct customer active at a monthly snapshot from January to June 2025. Tenure, plan, active days, and late-payment status are known at the snapshot. Churn is a binary simulated outcome for the following 30 days. The generator intentionally links churn to low activity, late payments, short tenure, and the Basic plan. Patterns are demonstrations of the generator and cannot be generalized to real customers.

This starter covers generation and SQL exploration. Model training, top-100 evaluation, and a dashboard are later milestones.
