# Schema and methodology

## Suggested star schema
FactPost(post_id, date_key, platform_key, content_key, views, likes, comments, shares) with Date, Platform and Content dimensions.

## Data preparation
See `analysis.py`. Duplicate business keys are removed; invalid numeric ranges and missing essential fields are excluded. Derived measures are documented in the script.

## Key test cases
- Duplicate primary/business key.
- Missing essential value.
- Boundary or invalid numeric values.
- Aggregation by category/period and reconciliation across tools.

## Acceptance criteria
Engagement formula documented; best posting day/hour and top content types ranked; zero-view rows handled.

## Important limitation
All supplied records are synthetic. They demonstrate the workflow and do not establish factual claims about a real organization.
