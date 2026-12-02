SELECT COUNT(*) AS customers,
       SUM(churned_next_30) AS customers_who_churned,
       ROUND(100.0 * AVG(churned_next_30), 2) AS churn_rate_pct
FROM subscriptions;

SELECT plan,
       COUNT(*) AS customers,
       SUM(churned_next_30) AS customers_who_churned,
       ROUND(100.0 * AVG(churned_next_30), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY plan
ORDER BY churn_rate_pct DESC;
