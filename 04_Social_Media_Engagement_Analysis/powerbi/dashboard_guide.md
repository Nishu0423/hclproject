# Power BI dashboard guide — Social Media Engagement Analysis

## Import
Home → Get Data → Text/CSV → select `output/cleaned_data.csv`. Confirm date and numeric data types. Rename table to `SOCIAL` or adjust DAX table names below.

## DAX measures
```DAX
Total Views = SUM(Social[views])
Total Likes = SUM(Social[likes])
Total Comments = SUM(Social[comments])
Total Shares = SUM(Social[shares])
Total Engagements = [Total Likes] + [Total Comments] + [Total Shares]
Engagement Rate % = DIVIDE([Total Engagements], [Total Views], 0) * 100
Post Count = DISTINCTCOUNT(Social[post_id])
```

## Recommended report layout
Cards: Total Views, Total Likes, Total Comments, Engagement Rate %, Post Count. Bar chart: engagement rate by content type. Column chart: views by platform. Line chart: monthly views. Matrix: posting day and hour by average engagement rate. Slicers: platform, content_type, topic, post_date.

## Interactions and validation
- Add at least 3 slicers and enable cross-filtering.
- Add drill-through to a detail page (product/student/restaurant/post).
- Compare card totals against `output/data_quality_report.csv` and Oracle query output.
- Use a clear title, refresh date, units and data-source note.
