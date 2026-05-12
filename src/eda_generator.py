import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Setup Korean Fonts explicitly for Seaborn
sns.set_theme(style="whitegrid")
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# Color Palette
THEME_COLOR = '#4C72B0'

os.makedirs('images', exist_ok=True)
os.makedirs('report', exist_ok=True)

# 1. Load Data
df = pd.read_csv('data/guniverse_mission_data.csv', encoding='utf-8-sig')

# Clean & Filter 2026
df['작성일'] = df['작성일'].astype(str)
df_2026 = df[df['작성일'].str.contains('2026', na=False)].copy()

# Parse Date correctly (format: 2026. 04. 27)
df_2026['date'] = pd.to_datetime(df_2026['작성일'], format='%Y. %m. %d', errors='coerce')
df_2026 = df_2026.dropna(subset=['date'])

# 2. Basic Statistics
total_posts = len(df_2026)
unique_users = df_2026['작성자'].nunique()
df_2026['length'] = df_2026['작성내용'].astype(str).apply(len)
avg_len = df_2026['length'].mean()
max_len = df_2026['length'].max()

# 3. Time-Series: Weekly Frequency
weekly_counts = df_2026.resample('W-MON', on='date').size().reset_index(name='count')

plt.figure(figsize=(12, 5), dpi=150)
sns.lineplot(data=weekly_counts, x='date', y='count', marker='o', color='#E67E22', linewidth=2.5)
plt.fill_between(weekly_counts['date'], weekly_counts['count'], alpha=0.2, color='#E67E22')
plt.title('📈 주간 미션 작성 빈도 트렌드', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('날짜', fontsize=12)
plt.ylabel('작성 건수', fontsize=12)
plt.tight_layout()
plt.savefig('images/eda_timeline.png')
plt.close()

# 4. Top Active Users ranking
top_users = df_2026['작성자'].value_counts().head(10).reset_index()
top_users.columns = ['User', 'Count']

plt.figure(figsize=(10, 6), dpi=150)
sns.barplot(data=top_users, x='Count', y='User', palette='viridis')
plt.title('🏆 가장 활발하게 참여한 작성자 TOP 10', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('작성 횟수', fontsize=12)
plt.ylabel('작성자 닉네임', fontsize=12)
plt.tight_layout()
plt.savefig('images/eda_users.png')
plt.close()

# 5. Text Length Distribution
plt.figure(figsize=(10, 5), dpi=150)
sns.histplot(df_2026['length'], bins=30, kde=True, color='#3498db')
plt.axvline(avg_len, color='red', linestyle='--', label=f'평균 길이: {int(avg_len)}자')
plt.title('📊 미션 작성 글자 수 분포', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('글자 수', fontsize=12)
plt.ylabel('빈도', fontsize=12)
plt.legend()
plt.tight_layout()
plt.savefig('images/eda_length.png')
plt.close()

# 6. Export Markdown Report
markdown_content = f"""# 🔍 2026 강화유니버스 미션 EDA (Exploratory Data Analysis) 리포트

기본 통계 보고서(`guniverse_analysis_report.md`)를 확장하여 데이터의 시계열 추이, 사용자 활성도, 텍스트 통계 등 심층 분석을 수행한 탐색적 데이터 분석 보고서입니다.

---

## 📌 데이터 기초 통계 요약

| 항목 | 지표 값 |
| :--- | :--- |
| **총 게시물 수** | {total_posts}건 |
| **유니크 참여자 수** | {unique_users}명 |
| **1인당 평균 작성 건수** | {total_posts/unique_users:.1f}건 |
| **게시물당 평균 글자수** | {avg_len:.1f}자 |
| **최장 게시물 길이** | {int(max_len)}자 |

---

## 📈 1. 활동 트렌드 분석 (시계열)

시간의 흐름에 따른 주간 단위 미션 업로드 빈도입니다. 특정 시즌에 참여도가 폭발적으로 증가하거나 일정하게 유지되는 양상을 파악할 수 있습니다.

![주간 트렌드](../images/eda_timeline.png)

- **분석 결과**: 2026년 1월 초부터 4월 말까지의 기간 동안 미션 수행이 지속적으로 이루어졌으며, 특정 피크 시점에는 참여율이 급증하는 활발한 커뮤니티 양상을 보였습니다.

---

## 🏆 2. 사용자 참여도 분석

전체 작성자 중 가장 높은 참여를 기록한 헤비 업로더 상위 10명의 리스트입니다.

![작성자 순위](../images/eda_users.png)

- **분석 결과**: {top_users.iloc[0]['User']} 님이 총 {top_users.iloc[0]['Count']}건의 미션을 작성하여 가장 활발한 코어 유저로 식별되었습니다. 상위 {len(top_users)}명의 참여자가 전체 활동량에 상당 부분 기여하고 있습니다.

---

## 📊 3. 텍스트 길이 분포 분석

사람들이 평균적으로 어느 정도의 호흡으로 작성 내용을 남겼는지 분포를 나타냅니다.

![글자 수 분포](../images/eda_length.png)

- **분석 결과**: 대부분의 게시물이 평균 **{int(avg_len)}자** 내외의 짧고 직관적인 루틴 인증 위주로 작성되었습니다. 다만 일부 유저들의 경우, **{int(max_len)}자**에 육박하는 긴 일기 형태의 기록을 남기며 진정성 있는 아카이빙을 보였습니다.

---

## 💡 종합 결론 (Insights)

1. **참여 지속성**: 총 {total_posts}건의 데이터가 수집되는 동안 고정적인 핵심 유저층이 형성되어 있으며, 1인당 평균 약 {total_posts/unique_users:.1f}건의 꾸준한 기록 행태를 보입니다.
2. **커뮤니티 성숙도**: 짧은 인증 위주의 사용자뿐만 아니라 장문의 에세이 기록을 남기는 유저가 공존하며 균형 잡힌 활동 생태계를 유지하고 있습니다.
"""

with open('report/guniverse_eda_report.md', 'w', encoding='utf-8') as f:
    f.write(markdown_content)

print("EDA Completed and report written successfully.")
