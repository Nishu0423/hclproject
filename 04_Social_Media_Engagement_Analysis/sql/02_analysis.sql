-- Analysis queries for Social Media Engagement Analysis
SELECT platform, COUNT(*) posts, SUM(views) views, ROUND(100*SUM(likes+comments+shares)/NULLIF(SUM(views),0),2) engagement_rate_pct FROM social_stg GROUP BY platform ORDER BY engagement_rate_pct DESC;
SELECT content_type, COUNT(*) posts, ROUND(AVG(engagement_rate_pct),2) avg_engagement_pct FROM social_stg GROUP BY content_type ORDER BY avg_engagement_pct DESC;
SELECT posting_day, ROUND(AVG(engagement_rate_pct),2) avg_engagement_pct FROM social_stg GROUP BY posting_day ORDER BY avg_engagement_pct DESC;

-- Reconciliation
SELECT COUNT(*) row_count FROM social_stg;
