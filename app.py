import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10,6)

# 1. Đọc dữ liệu từ Excel
file_path = 'sales_data.xlsx'  # Thay đường dẫn tới file của bạn
df = pd.read_excel(file_path)

# 2. Khám phá dữ liệu
print("5 dòng đầu:")
print(df.head())

print("\nThông tin dataset:")
print(df.info())

print("\nThống kê mô tả:")
print(df.describe())

print("\nSố lượng sản phẩm theo danh mục:")
print(df['Danh_mục'].value_counts())

# 3. Phân tích dữ liệu
# Tổng doanh thu
total_revenue = df['Doanh_thu'].sum()
print(f"\nTổng doanh thu: {total_revenue}")

# Doanh thu trung bình theo danh mục
avg_revenue_category = df.groupby('Danh_mục')['Doanh_thu'].mean()
print("\nDoanh thu trung bình theo danh mục:")
print(avg_revenue_category)

# Số lượng bán trung bình
avg_quantity = df['Số_lượng_bán'].mean()
print(f"\nSố lượng bán trung bình: {avg_quantity:.2f}")

# Doanh thu theo ngày
daily_revenue = df.groupby('Ngày')['Doanh_thu'].sum()

# 4. Trực quan hóa dữ liệu

# 4.1 Doanh thu theo ngày
plt.figure(figsize=(12,6))
sns.lineplot(x='Ngày', y='Doanh_thu', data=df, marker='o')
plt.title('Doanh thu theo ngày')
plt.xlabel('Ngày')
plt.ylabel('Doanh thu')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4.2 Doanh thu trung bình theo danh mục
plt.figure(figsize=(8,5))
sns.barplot(x=avg_revenue_category.index, y=avg_revenue_category.values, palette='viridis')
plt.title('Doanh thu trung bình theo danh mục')
plt.xlabel('Danh mục')
plt.ylabel('Doanh thu trung bình')
plt.show()

# 4.3 Phân phối doanh thu
plt.figure(figsize=(8,5))
sns.histplot(df['Doanh_thu'], bins=15, kde=True, color='skyblue')
plt.title('Phân phối doanh thu')
plt.xlabel('Doanh thu')
plt.ylabel('Số lượng')
plt.show()

# 4.4 Scatter số lượng bán vs doanh thu theo danh mục
plt.figure(figsize=(8,5))
sns.scatterplot(x='Số_lượng_bán', y='Doanh_thu', hue='Danh_mục', data=df, palette='Set2', s=100)
plt.title('Mối quan hệ giữa số lượng bán và doanh thu')
plt.xlabel('Số lượng bán')
plt.ylabel('Doanh thu')
plt.show()

# 4.5 Ma trận tương quan
correlation = df[['Số_lượng_bán', 'Giá', 'Doanh_thu']].corr()
print("\nMa trận tương quan:")
print(correlation)

plt.figure(figsize=(6,5))
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Ma trận tương quan')
plt.show()
