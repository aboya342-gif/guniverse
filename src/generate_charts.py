import json
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Custom Styling
sns.set_theme(style="whitegrid")

# Set Korean Font explicitly after set_theme overrides
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

plt.rcParams.update({
    'figure.facecolor': '#ffffff',
    'axes.facecolor': '#ffffff',
    'text.color': '#333333',
    'axes.labelcolor': '#333333',
    'xtick.color': '#333333',
    'ytick.color': '#333333',
    'font.size': 12
})

# Load Precomputed Data
with open('data/analysis_results.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

os.makedirs('images', exist_ok=True)

def save_bar_chart(items, title, color_palette, save_name):
    names = [x[0] for x in items][:5]
    counts = [x[1] for x in items][:5]
    percentages = [x[2] for x in items][:5]
    
    # Reverse sort for top-to-bottom bar chart
    names = list(reversed(names))
    counts = list(reversed(counts))
    percentages = list(reversed(percentages))

    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    
    bars = ax.barh(names, percentages, color=sns.color_palette(color_palette, 5), edgecolor='white', linewidth=1)
    
    # Add labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        ax.text(width + 0.2, bar.get_y() + bar.get_height()/2, 
                f'{width}% ({counts[i]}건)', 
                va='center', fontweight='bold', color='#444444')

    ax.set_title(title, fontsize=18, fontweight='bold', pad=20)
    ax.set_xlabel('비율 (%)', fontsize=12)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
    plt.tight_layout()
    plt.savefig(f'images/{save_name}', bbox_inches='tight')
    plt.close()

def save_donut_chart(items, title, color_palette, save_name):
    # Donut works best for feelings to show composition
    labels = [x[0] for x in items][:5]
    sizes = [x[2] for x in items][:5]
    
    fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
    
    # Colors
    colors = sns.color_palette(color_palette, len(labels))
    
    # Wedgeprops for donut hole
    wedgeprops={'width': 0.4, 'edgecolor': 'w', 'linewidth': 2}
    
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90,
           colors=colors, pctdistance=0.85, wedgeprops=wedgeprops,
           textprops={'fontsize': 13, 'fontweight': 'bold'})
    
    # Add a circle at center
    centre_circle = plt.Circle((0,0),0.60,fc='white')
    fig.gca().add_artist(centre_circle)
    
    ax.axis('equal')  
    plt.title(title, fontsize=18, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig(f'images/{save_name}', bbox_inches='tight')
    plt.close()

# Execute Generation
print("Generating Places Chart...")
save_bar_chart(data['All Places'], "📍 2026 잠시섬 최다 언급 장소 TOP 5", "crest", "places.png")

print("Generating Feelings Donut Chart...")
save_donut_chart(data['All Feelings'], "❤️ 잠시섬 경험자들의 감정 분포 TOP 5", "pastel", "feelings.png")

print("Generating Keywords Chart...")
save_bar_chart(data['All Keywords'], "🏷️ 강화유니버스 주요 활동 키워드 TOP 5", "flare", "keywords.png")

print("All charts successfully saved in images/ directory.")
