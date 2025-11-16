
# Đồ án phân tích dữ liệu bán hàng Sales Data Analysis
---
[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
---

## 📌 About

Dự án phân tích dữ liệu bán hàng được xây dựng nhằm:

- Phân tích và trực quan hóa doanh thu, số lượng bán theo sản phẩm và danh mục.
- Hiểu xu hướng bán hàng, xác định sản phẩm/danh mục mang lại doanh thu cao.
- Cung cấp biểu đồ, thống kê chi tiết hỗ trợ ra quyết định kinh doanh.

### Các yêu cầu chính

- **Khám phá dữ liệu (Exploratory Data Analysis)**: Xem thông tin, thống kê mô tả.
- **Phân tích tổng hợp**: Doanh thu tổng, doanh thu trung bình theo danh mục, số lượng bán trung bình.
- **Trực quan hóa dữ liệu**: Line chart, Bar chart, Histogram, Scatter plot, Heatmap.
- **Tương quan dữ liệu**: Xác định mối quan hệ giữa giá, số lượng bán và doanh thu.

---

### 🛠 Built With

* [![Python][Python]][Python-url] – Ngôn ngữ lập trình  
* [![NumPy][NumPy]][NumPy-url] – Xử lý dữ liệu số  
* [![Pandas][Pandas]][Pandas-url] – Quản lý dữ liệu bảng  
* [![Matplotlib][Matplotlib]][Matplotlib-url] – Trực quan hóa dữ liệu  
* [![Seaborn][Seaborn]][Seaborn-url] – Trực quan hóa nâng cao  

---

## 🚀 Getting Started

Hướng dẫn chạy dự án trên máy local.

### Prerequisites
- Python 3.x
- pip
- Thư viện: pandas, numpy, matplotlib, seaborn, openpyxl

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

### Installation

1. Tải hoặc clone repo:

```bash
git clone https://github.com/tda234574534243/phan-tich-du-lieu.git
cd sales-data-analysis
```

2. Tạo file Excel dữ liệu bán hàng (`sales_data.xlsx`) bằng script:

```bash
python generate_excel.py
```

3. Chạy script phân tích:

```bash
python analysis.py
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## 📂 Usage

- Xem **thống kê dữ liệu**: `df.head()`, `df.describe()`, `df['Danh_mục'].value_counts()`  
- Phân tích tổng hợp: tổng doanh thu, doanh thu trung bình, số lượng bán trung bình.  
- Trực quan hóa: line chart, bar chart, histogram, scatter plot, heatmap.  
- Hiểu **xu hướng bán hàng và mối quan hệ giữa các chỉ số**.

---

## 🛣 Roadmap

- [x] Khám phá dữ liệu  
- [x] Phân tích tổng hợp  
- [x] Trực quan hóa dữ liệu  
- [x] Heatmap tương quan  
- [ ] Báo cáo insight nâng cao  

Xem [issues](https://github.com/tda234574534243/phan-tich-du-lieu/issues) để theo dõi tiến độ và đề xuất tính năng.

---

## 🤝 Contributing

Đóng góp luôn được hoan nghênh!

1. Fork dự án  
2. Tạo nhánh mới (`git checkout -b feature/somethingfun`)  
3. Commit thay đổi (`git commit -m 'Add somethingfun'`)  
4. Push (`git push origin feature/somethingfun`)  
5. Tạo Pull Request  

Cảm ơn những người đã đóng góp ✨

---

## 📜 License

Distributed under the MIT License. See `LICENSE.txt` for more information.

---

## 📧 Contact

Nhóm phát triển: yourname@example.com  

Link project: [https://github.com/tda234574534243/phan-tich-du-lieu](https://github.com/tda234574534243/phan-tich-du-lieu)

---

## 🙌 Acknowledgments

- [NumPy](https://numpy.org/)  
- [Pandas](https://pandas.pydata.org/)  
- [Matplotlib](https://matplotlib.org/)  
- [Seaborn](https://seaborn.pydata.org/)  

---

[Python]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/

[NumPy]: https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white
[NumPy-url]: https://numpy.org/

[Pandas]: https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white
[Pandas-url]: https://pandas.pydata.org/

[Matplotlib]: https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white
[Matplotlib-url]: https://matplotlib.org/

[Seaborn]: https://img.shields.io/badge/Seaborn-77AC30?style=for-the-badge&logo=seaborn&logoColor=white
[Seaborn-url]: https://seaborn.pydata.org/

[contributors-shield]: https://img.shields.io/github/contributors/tda234574534243/phan-tich-du-lieu.svg?style=for-the-badge
[contributors-url]: https://github.com/tda234574534243/phan-tich-du-lieu/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/tda234574534243/phan-tich-du-lieu.svg?style=for-the-badge
[forks-url]: https://github.com/tda234574534243/phan-tich-du-lieu/network/members
[stars-shield]: https://img.shields.io/github/stars/tda234574534243/phan-tich-du-lieu.svg?style=for-the-badge
[stars-url]: https://github.com/tda234574534243/phan-tich-du-lieu/stargazers
[issues-shield]: https://img.shields.io/github/issues/tda234574534243/phan-tich-du-lieu.svg?style=for-the-badge
[issues-url]: https://github.com/tda234574534243/phan-tich-du-lieu/issues
