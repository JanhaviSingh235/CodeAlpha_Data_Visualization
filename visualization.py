import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set a clean corporate design style
sns.set_theme(style="whitegrid")

print("\n=========================================")
print("📊 TASK 3: ADVANCED DATA VISUALIZATION")
print("=========================================")

# 1. Generate a stable, local business dataset (Zero network errors!)
np.random.seed(42)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
categories = ['Electronics', 'Clothing', 'Home Decor', 'Office Supplies']

data = {
    'Month': np.repeat(months, len(categories)),
    'Category': categories * len(months),
    'Sales_USD': np.random.randint(15000, 50000, size=len(months) * len(categories)),
    'Profit_Margin': np.random.uniform(10, 35, size=len(months) * len(categories))
}
df = pd.DataFrame(data)
print("✔ Local dataset generated perfectly.")

# 2. Design Figure 1: Total Sales Revenue Trend
plt.figure(figsize=(10, 5))
monthly_sales = df.groupby('Month')['Sales_USD'].sum().reindex(months)
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o', color='#4A90E2', linewidth=2.5)
plt.title('2026 Corporate Sales Revenue Trend', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.tight_layout()
plt.savefig('figure_1_sales_trend.png', dpi=300)
plt.close()
print("✔ Chart 1 saved as 'figure_1_sales_trend.png'")

# 3. Design Figure 2: Category Performance Breakdown
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x='Category', y='Sales_USD', hue='Category', palette='viridis', legend=False)
plt.title('Product Category Performance Comparison', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Product Category', fontsize=12)
plt.ylabel('Average Sales ($)', fontsize=12)
plt.tight_layout()
plt.savefig('figure_2_category_performance.png', dpi=300)
plt.close()
print("✔ Chart 2 saved as 'figure_2_category_performance.png'")

print("\n🎉 Task 3 Completed Successfully! High-res dashboard images are ready.")