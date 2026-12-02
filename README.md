# Customer Retention and Churn Analytics
[Open the live customer retention dashboard](https://iamikiaonose-cell.github.io/customer-retention-analytics/churn_dashboard.html)




This project uses 6,000 synthetic subscription records to explore churn in
SQLite and rank customers for outreach with a Python logistic regression model.

On held-out June 2025 data, the model identified 35 simulated cancellations
among its top 100 customers. A least-active-first rule identified 31 at the
same outreach limit. The project did not measure whether outreach would
prevent cancellations.

Open churn.sqlite using a new SQLite connection and run analysis.sql. To rebuild the CSV and database, run python generate.py in this folder using Python 3.12. The rebuild replaces the generated table.

Each row represents one distinct customer active at a monthly snapshot from January to June 2025. Tenure, plan, active days, and late-payment status are known at the snapshot. Churn is a binary simulated outcome for the following 30 days. The generator intentionally links churn to low activity, late payments, short tenure, and the Basic plan. Patterns are demonstrations of the generator and cannot be generalized to real customers.


