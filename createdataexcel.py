import numpy as np
import pandas as pd

# Seed để dữ liệu ổn định
np.random.seed(42)

# Tạo dữ liệu
ngay = pd.date_range(start='2025-01-01', periods=100, freq='D')
san_pham = ['iPhone 14', 'Samsung S23', 'MacBook Air', 'Dell XPS', 'iPad Pro', 'Samsung Tab']
danh_muc = {
    'iPhone 14': 'Điện thoại',
    'Samsung S23': 'Điện thoại',
    'MacBook Air': 'Laptop',
    'Dell XPS': 'Laptop',
    'iPad Pro': 'Tablet',
    'Samsung Tab': 'Tablet'
}
gia = {
    'iPhone 14': 3000,
    'Samsung S23': 2500,
    'MacBook Air': 4000,
    'Dell XPS': 3500,
    'iPad Pro': 2000,
    'Samsung Tab': 1800
}

# Tạo danh sách dữ liệu
data_list = []
for _ in range(100):
    sp = np.random.choice(san_pham)
    so_luong = np.random.randint(1, 20)
    data_list.append({
        'Ngày': np.random.choice(ngay),
        'Sản_phẩm': sp,
        'Danh_mục': danh_muc[sp],
        'Số_lượng_bán': so_luong,
        'Giá': gia[sp],
        'Doanh_thu': so_luong * gia[sp]
    })

# Chuyển thành DataFrame
df = pd.DataFrame(data_list)

# Lưu file Excel
file_path = 'sales_data.xlsx'
df.to_excel(file_path, index=False)

print(f"Đã tạo file Excel: {file_path}")
