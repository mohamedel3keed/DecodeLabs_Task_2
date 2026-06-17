# ============================================================
# Project 2: Exploratory Data Analysis (EDA)
# Dataset: E-Commerce Orders
# DecodeLabs Internship - Batch 2026
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ── 0. LOAD DATA ─────────────────────────────────────────────
df = pd.read_excel("cleaned_dataset.xlsx")
print("=" * 55)
print("  DATA LOADED SUCCESSFULLY")
print("=" * 55)
print(f"  Rows    : {df.shape[0]}")
print(f"  Columns : {df.shape[1]}")
print(f"  Columns : {list(df.columns)}")

# ── 1. BASIC STATISTICS ──────────────────────────────────────
print("\n" + "=" * 55)
print("  1. BASIC STATISTICS")
print("=" * 55)
print(df[['Quantity', 'UnitPrice', 'TotalPrice', 'ItemsInCart']].describe().round(2))

print("\n--- Mean / Median / Count ---")
for col in ['TotalPrice', 'UnitPrice', 'Quantity']:
    print(f"\n{col}:")
    print(f"  Mean   : {df[col].mean():.2f}")
    print(f"  Median : {df[col].median():.2f}")
    print(f"  Count  : {df[col].count()}")

# ── 2. OUTLIER DETECTION (IQR METHOD) ───────────────────────
print("\n" + "=" * 55)
print("  2. OUTLIER DETECTION (IQR Method)")
print("=" * 55)

for col in ['TotalPrice', 'UnitPrice']:
    Q1  = df[col].quantile(0.25)
    Q3  = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"\n{col}:")
    print(f"  Q1={Q1:.2f}  Q3={Q3:.2f}  IQR={IQR:.2f}")
    print(f"  Lower Bound : {lower:.2f}")
    print(f"  Upper Bound : {upper:.2f}")
    print(f"  Outliers Found : {len(outliers)}")

# ── 3. TRENDS ANALYSIS ──────────────────────────────────────
print("\n" + "=" * 55)
print("  3. TRENDS ANALYSIS")
print("=" * 55)

# Best selling products
print("\n--- Top Products by Orders ---")
print(df['Product'].value_counts())

# Order status distribution
print("\n--- Order Status Distribution ---")
print(df['OrderStatus'].value_counts())

# Payment method distribution
print("\n--- Payment Methods ---")
print(df['PaymentMethod'].value_counts())

# Top referral sources
print("\n--- Top Referral Sources ---")
print(df['ReferralSource'].value_counts())

# ── 4. CORRELATION ANALYSIS ──────────────────────────────────
print("\n" + "=" * 55)
print("  4. CORRELATION ANALYSIS")
print("=" * 55)
corr = df[['Quantity', 'UnitPrice', 'TotalPrice', 'ItemsInCart']].corr().round(2)
print(corr)

# ── 5. VISUALIZATIONS ────────────────────────────────────────
plt.style.use('seaborn-v0_8-darkgrid')
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle("EDA - E-Commerce Orders Dashboard", fontsize=16, fontweight='bold')

# Chart 1: TotalPrice Distribution
axes[0, 0].hist(df['TotalPrice'], bins=30, color='steelblue', edgecolor='white')
axes[0, 0].set_title('TotalPrice Distribution')
axes[0, 0].set_xlabel('Total Price')
axes[0, 0].set_ylabel('Frequency')

# Chart 2: Boxplot - TotalPrice (outlier detection)
axes[0, 1].boxplot(df['TotalPrice'], patch_artist=True,
                   boxprops=dict(facecolor='lightcoral'))
axes[0, 1].set_title('TotalPrice Boxplot (Outliers)')
axes[0, 1].set_ylabel('Total Price')

# Chart 3: Top Products
product_counts = df['Product'].value_counts()
axes[0, 2].bar(product_counts.index, product_counts.values, color='mediumseagreen')
axes[0, 2].set_title('Orders by Product')
axes[0, 2].set_xlabel('Product')
axes[0, 2].set_ylabel('Count')
axes[0, 2].tick_params(axis='x', rotation=45)

# Chart 4: Order Status
status_counts = df['OrderStatus'].value_counts()
axes[1, 0].pie(status_counts, labels=status_counts.index, autopct='%1.1f%%',
               colors=sns.color_palette("pastel"))
axes[1, 0].set_title('Order Status Distribution')

# Chart 5: Referral Source
ref_counts = df['ReferralSource'].value_counts()
axes[1, 1].barh(ref_counts.index, ref_counts.values, color='mediumpurple')
axes[1, 1].set_title('Referral Sources')
axes[1, 1].set_xlabel('Count')

# Chart 6: Correlation Heatmap
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=axes[1, 2], fmt='.2f')
axes[1, 2].set_title('Correlation Heatmap')

plt.tight_layout()
plt.savefig("EDA_Dashboard.png", dpi=150, bbox_inches='tight')
plt.show()
print("\nDashboard saved as: EDA_Dashboard.png")

# ── 6. KEY OBSERVATIONS (SO WHAT?) ───────────────────────────
print("\n" + "=" * 55)
print("  5. KEY OBSERVATIONS")
print("=" * 55)

top_product  = df['Product'].value_counts().idxmax()
top_status   = df['OrderStatus'].value_counts().idxmax()
top_referral = df['ReferralSource'].value_counts().idxmax()
avg_total    = df['TotalPrice'].mean()
median_total = df['TotalPrice'].median()
skew_note    = "RIGHT-SKEWED (mean > median)" if avg_total > median_total else "LEFT-SKEWED"

print(f"""
  1. Most ordered product    : {top_product}
  2. Most common order status: {top_status}
  3. Top referral source     : {top_referral}
  4. Average order value     : {avg_total:.2f}
  5. Median order value      : {median_total:.2f}
  6. Distribution            : {skew_note}
     -> Standard marketing may miss the majority of customers.
        A segmented pricing strategy is recommended.
""")

print("=" * 55)
print("  EDA COMPLETE - Project 2 Done! ✅")
print("=" * 55)