"""Reproducible analysis for Social Media Engagement Analysis. Synthetic learning dataset."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "social_media_posts.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA)
raw_rows = len(df)
df = df.drop_duplicates(subset=['post_id']).copy()
df['post_date'] = pd.to_datetime(df['post_date'], errors='coerce')
for c in ['views','likes','comments','shares']:
    df[c] = pd.to_numeric(df[c], errors='coerce')
df = df.dropna(subset=['post_id','post_date','views','likes','comments','shares'])
df = df[(df[['views','likes','comments','shares']] >= 0).all(axis=1)]
df['engagements'] = df.likes + df.comments + df.shares
df['engagement_rate_pct'] = np.where(df.views > 0, df.engagements / df.views * 100, 0)
df['posting_day'] = df.post_date.dt.day_name()
df['posting_hour'] = pd.to_datetime(df.post_time, format='%H:%M', errors='coerce').dt.hour
df['month'] = df.post_date.dt.to_period('M').astype(str)
print('Total views:', int(df.views.sum()))
print('Total likes:', int(df.likes.sum()))
print('Total comments:', int(df.comments.sum()))
print('Overall engagement rate %:', round(100*df.engagements.sum()/df.views.sum(),2) if df.views.sum() else 0)
print(df.groupby('content_type').agg(posts=('post_id','nunique'), views=('views','sum'), engagements=('engagements','sum')).sort_values('views',ascending=False))
df.to_csv(OUT / "cleaned_data.csv", index=False)
qa = pd.DataFrame({"check":["raw_rows","clean_rows","removed_rows","duplicate_key_count"],"value":[raw_rows,len(df),raw_rows-len(df),raw_rows-len(df.drop_duplicates())]})
qa.to_csv(OUT / "data_quality_report.csv", index=False)
print("\\nSaved:", OUT / "cleaned_data.csv")
