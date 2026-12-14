-- Run in Oracle SQL Developer
CREATE TABLE social_stg (
  post_id VARCHAR2(20), platform VARCHAR2(30), post_date DATE, post_time VARCHAR2(5), content_type VARCHAR2(30), topic VARCHAR2(40), views NUMBER, likes NUMBER, comments NUMBER, shares NUMBER, engagements NUMBER, engagement_rate_pct NUMBER(10,4), posting_day VARCHAR2(15), posting_hour NUMBER, month_key VARCHAR2(7)
);
-- Import output/cleaned_data.csv into this table using SQL Developer:
-- Right-click table > Import Data > select CSV > map columns.
-- Ensure DATE columns are parsed as YYYY-MM-DD (or use staging VARCHAR2 then TO_DATE).
