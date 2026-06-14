"""
UAE Retail Sales Performance Analysis
======================================
Business Question:
Which product categories, regions, and customer segments drive the highest
revenue and profitability in UAE retail, and what actionable opportunities exist?

Author : Rudranil Ganguly
Tools  : Python (Pandas, Matplotlib, Seaborn) | Power BI
Dataset: UAE Retail Sales 2023-2024 (2,500 transactions)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── STYLE ──────────────────────────────────────────────────────────────────
NAVY       = '#1B3A5C'
BLUE       = '#2563A8'
LIGHT_BLUE = '#5B9BD5'
TEAL       = '#17A589'
AMBER      = '#E67E22'
RED        = '#C0392B'
GRAY       = '#7F8C8D'
LIGHT_GRAY = '#ECF0F1'
WHITE      = '#FFFFFF'
PALETTE    = [NAVY, BLUE, LIGHT_BLUE, TEAL, AMBER, RED]

plt.rcParams.update({
    'font.family':       'DejaVu Sans',
    'axes.spines.top':   False,
    'axes.spines.right': False,
    'axes.grid':         True,
    'grid.alpha':        0.3,
    'grid.linestyle':    '--',
    'figure.facecolor':  WHITE,
    'axes.facecolor':    WHITE,
    'text.color':        NAVY,
    'axes.labelcolor':   NAVY,
    'xtick.color':       GRAY,
    'ytick.color':       GRAY,
})

def save(fig, name):
    fig.savefig(f'charts/{name}.png', dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close(fig)
    print(f'  ✓  charts/{name}.png saved')

def aed(val):
    if val >= 1_000_000:
        return f'AED {val/1_000_000:.1f}M'
    if val >= 1_000:
        return f'AED {val/1_000:.0f}K'
    return f'AED {val:.0f}'

# ── LOAD DATA ──────────────────────────────────────────────────────────────
df = pd.read_csv('data/uae_retail_sales.csv', parse_dates=['order_date'])
print(f'\nDataset: {len(df):,} transactions  |  '
      f'{df["order_date"].min().date()} → {df["order_date"].max().date()}')
print(f'Total Revenue : {aed(df.revenue_aed.sum())}')
print(f'Total Profit  : {aed(df.profit_aed.sum())}')
print(f'Avg Margin    : {df.profit_margin_pct.mean():.1f}%\n')


# ══════════════════════════════════════════════════════════════════════════
# CHART 1 — Revenue & Profit by Category
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 1: Revenue & Profit by Category ...')
cat = (df.groupby('category')
         .agg(revenue=('revenue_aed','sum'), profit=('profit_aed','sum'),
              orders=('order_id','count'))
         .assign(margin=lambda x: (x.profit/x.revenue*100).round(1))
         .sort_values('revenue', ascending=True))

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Revenue & Profitability by Product Category', fontsize=15,
             fontweight='bold', color=NAVY, y=1.01)

# Revenue bar
bars = axes[0].barh(cat.index, cat.revenue/1000, color=BLUE, height=0.6)
axes[0].set_xlabel('Revenue (AED Thousands)', color=GRAY)
axes[0].set_title('Total Revenue', fontweight='bold', color=NAVY)
for bar, val in zip(bars, cat.revenue):
    axes[0].text(bar.get_width()+5, bar.get_y()+bar.get_height()/2,
                 aed(val), va='center', fontsize=9, color=NAVY)

# Margin bar
colors_m = [TEAL if m >= cat.margin.mean() else AMBER for m in cat.margin]
bars2 = axes[1].barh(cat.index, cat.margin, color=colors_m, height=0.6)
axes[1].axvline(cat.margin.mean(), color=RED, linestyle='--', linewidth=1.2,
                label=f'Avg {cat.margin.mean():.1f}%')
axes[1].set_xlabel('Profit Margin (%)', color=GRAY)
axes[1].set_title('Profit Margin %', fontweight='bold', color=NAVY)
axes[1].legend(fontsize=9)
for bar, val in zip(bars2, cat.margin):
    axes[1].text(bar.get_width()+0.2, bar.get_y()+bar.get_height()/2,
                 f'{val}%', va='center', fontsize=9, color=NAVY)

plt.tight_layout()
save(fig, '01_revenue_profit_by_category')


# ══════════════════════════════════════════════════════════════════════════
# CHART 2 — Monthly Revenue Trend (2023 vs 2024)
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 2: Monthly Revenue Trend ...')
monthly = (df.groupby(['year','month'])['revenue_aed']
             .sum().reset_index())
month_names = ['Jan','Feb','Mar','Apr','May','Jun',
               'Jul','Aug','Sep','Oct','Nov','Dec']

fig, ax = plt.subplots(figsize=(13, 5))
for yr, color, marker in [(2023, BLUE, 'o'), (2024, TEAL, 's')]:
    yd = monthly[monthly.year==yr].set_index('month')['revenue_aed']
    yd = yd.reindex(range(1,13))
    ax.plot(range(1,13), yd/1000, marker=marker, linewidth=2.2,
            color=color, label=str(yr), markersize=7)
    for m, v in yd.items():
        if not np.isnan(v):
            ax.annotate(f'{v/1000:.0f}K', (m, v/1000),
                        textcoords='offset points', xytext=(0,8),
                        ha='center', fontsize=8, color=color)

ax.set_xticks(range(1,13))
ax.set_xticklabels(month_names)
ax.set_ylabel('Revenue (AED Thousands)', color=GRAY)
ax.set_title('Monthly Revenue Trend — 2023 vs 2024', fontsize=14,
             fontweight='bold', color=NAVY)
ax.legend(fontsize=10)

# Q4 highlight
ax.axvspan(10.5, 12.5, alpha=0.08, color=AMBER, label='Q4 peak')
ax.text(11.5, ax.get_ylim()[1]*0.92, 'Q4\nPeak', ha='center',
        fontsize=9, color=AMBER, fontweight='bold')
plt.tight_layout()
save(fig, '02_monthly_revenue_trend')


# ══════════════════════════════════════════════════════════════════════════
# CHART 3 — Revenue by Region
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 3: Revenue by Region ...')
reg = (df.groupby('region')
         .agg(revenue=('revenue_aed','sum'),
              profit=('profit_aed','sum'),
              orders=('order_id','count'))
         .assign(aov=lambda x: (x.revenue/x.orders).round(0))
         .sort_values('revenue', ascending=False))

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Regional Sales Performance', fontsize=15,
             fontweight='bold', color=NAVY)

# Pie
wedges, texts, autotexts = axes[0].pie(
    reg.revenue, labels=reg.index, autopct='%1.1f%%',
    colors=PALETTE[:len(reg)], startangle=90,
    wedgeprops={'edgecolor': WHITE, 'linewidth': 2})
for at in autotexts:
    at.set_fontsize(9)
    at.set_color(WHITE)
    at.set_fontweight('bold')
axes[0].set_title('Revenue Share by Emirate', fontweight='bold', color=NAVY)

# AOV bar
bars = axes[1].bar(reg.index, reg.aov, color=PALETTE[:len(reg)], width=0.55)
axes[1].set_ylabel('Average Order Value (AED)', color=GRAY)
axes[1].set_title('Average Order Value by Region', fontweight='bold', color=NAVY)
for bar, val in zip(bars, reg.aov):
    axes[1].text(bar.get_x()+bar.get_width()/2, bar.get_height()+8,
                 f'AED {val:,.0f}', ha='center', fontsize=9, color=NAVY)

plt.tight_layout()
save(fig, '03_revenue_by_region')


# ══════════════════════════════════════════════════════════════════════════
# CHART 4 — Customer Segment × Channel Heatmap
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 4: Segment × Channel Heatmap ...')
heat = (df.groupby(['customer_segment','channel'])['revenue_aed']
          .sum().unstack(fill_value=0))
heat_k = heat / 1000

fig, ax = plt.subplots(figsize=(9, 5))
sns.heatmap(heat_k, annot=True, fmt='.0f', cmap='Blues',
            linewidths=0.5, linecolor=LIGHT_GRAY,
            annot_kws={'size':11,'weight':'bold','color':NAVY},
            ax=ax, cbar_kws={'label':'Revenue (AED Thousands)'})
ax.set_title('Revenue Heatmap — Customer Segment × Sales Channel\n(AED Thousands)',
             fontsize=13, fontweight='bold', color=NAVY, pad=12)
ax.set_xlabel('Sales Channel', color=GRAY)
ax.set_ylabel('Customer Segment', color=GRAY)
plt.tight_layout()
save(fig, '04_segment_channel_heatmap')


# ══════════════════════════════════════════════════════════════════════════
# CHART 5 — Discount vs Profit Margin Scatter
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 5: Discount Impact Analysis ...')
disc = (df.groupby('discount_pct')
          .agg(avg_margin=('profit_margin_pct','mean'),
               total_revenue=('revenue_aed','sum'),
               orders=('order_id','count'))
          .reset_index())

fig, ax = plt.subplots(figsize=(10, 5))
sc = ax.scatter(disc.discount_pct, disc.avg_margin,
                s=disc.orders*4, c=disc.total_revenue,
                cmap='Blues', alpha=0.85, edgecolors=NAVY, linewidth=0.8)
plt.colorbar(sc, ax=ax, label='Total Revenue (AED)')
ax.set_xlabel('Discount %', color=GRAY)
ax.set_ylabel('Average Profit Margin %', color=GRAY)
ax.set_title('Discount Rate vs Profit Margin\n(bubble size = number of orders)',
             fontsize=13, fontweight='bold', color=NAVY)
ax.axvline(10, color=AMBER, linestyle='--', linewidth=1.2,
           label='10% discount threshold')
ax.legend(fontsize=9)
plt.tight_layout()
save(fig, '05_discount_impact')


# ══════════════════════════════════════════════════════════════════════════
# CHART 6 — Top Sub-Categories by Revenue
# ══════════════════════════════════════════════════════════════════════════
print('Building Chart 6: Top Sub-Categories ...')
subcat = (df.groupby(['category','sub_category'])
            .agg(revenue=('revenue_aed','sum'),
                 margin=('profit_margin_pct','mean'))
            .reset_index()
            .sort_values('revenue', ascending=False)
            .head(12))

fig, ax = plt.subplots(figsize=(13, 6))
cat_colors = {c: PALETTE[i] for i, c in enumerate(subcat.category.unique())}
colors = [cat_colors[c] for c in subcat.category]
bars = ax.barh(subcat.sub_category + ' (' + subcat.category + ')',
               subcat.revenue/1000, color=colors, height=0.65)
ax.set_xlabel('Revenue (AED Thousands)', color=GRAY)
ax.set_title('Top 12 Sub-Categories by Revenue', fontsize=14,
             fontweight='bold', color=NAVY)
for bar, val, margin in zip(bars, subcat.revenue, subcat.margin):
    ax.text(bar.get_width()+2, bar.get_y()+bar.get_height()/2,
            f'{aed(val)}  |  {margin:.0f}% margin',
            va='center', fontsize=8.5, color=NAVY)
legend_patches = [mpatches.Patch(color=v, label=k) for k,v in cat_colors.items()]
ax.legend(handles=legend_patches, fontsize=9, loc='lower right')
plt.tight_layout()
save(fig, '06_top_subcategories')


# ══════════════════════════════════════════════════════════════════════════
# SUMMARY STATS
# ══════════════════════════════════════════════════════════════════════════
print('\n' + '='*55)
print('KEY FINDINGS')
print('='*55)

top_cat = df.groupby('category')['revenue_aed'].sum().idxmax()
top_cat_rev = df.groupby('category')['revenue_aed'].sum().max()
top_cat_pct = top_cat_rev / df.revenue_aed.sum() * 100

top_reg = df.groupby('region')['revenue_aed'].sum().idxmax()
top_reg_pct = df.groupby('region')['revenue_aed'].sum().max() / df.revenue_aed.sum() * 100

q4_rev = df[df.quarter=='Q4']['revenue_aed'].sum()
q1_rev = df[df.quarter=='Q1']['revenue_aed'].sum()
q4_uplift = (q4_rev - q1_rev) / q1_rev * 100

best_margin_cat = df.groupby('category')['profit_margin_pct'].mean().idxmax()
best_margin_val = df.groupby('category')['profit_margin_pct'].mean().max()

high_disc_margin = df[df.discount_pct>15]['profit_margin_pct'].mean()
low_disc_margin  = df[df.discount_pct<=5]['profit_margin_pct'].mean()

print(f'1. {top_cat} is the top revenue category ({top_cat_pct:.1f}% of total revenue = {aed(top_cat_rev)})')
print(f'2. Dubai dominates with {top_reg_pct:.1f}% of all UAE retail revenue')
print(f'3. Q4 revenue is {q4_uplift:.1f}% higher than Q1 — strongest seasonal peak')
print(f'4. {best_margin_cat} has the highest profit margin at {best_margin_val:.1f}%')
print(f'5. Discounts >15% reduce margin by {low_disc_margin-high_disc_margin:.1f}pp vs ≤5% discount orders')
print(f'\nAll charts saved to charts/ folder')
print('='*55)
