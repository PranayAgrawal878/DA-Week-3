# 📊 Sales Data Analysis Report

## 🔍 Project Overview
This project analyzes a sales dataset to derive meaningful business insights such as:
- Average sales per unit
- Best-selling product by revenue
- Region-wise best products by revenue and quantity

The analysis helps understand both **financial performance** and **product popularity**.

---

## 🛠️ Tools & Technologies Used
- Python
- pandas library
- CSV file handling

---

## 📁 Dataset Description
The dataset contains the following columns:
- **Product**: Name of the product
- **Region**: Sales region
- **Quantity**: Number of units sold
- **Total_Sales**: Total revenue generated

---

## 🧹 Data Preparation
- Loaded the CSV file using pandas
- Verified column names and data types
- Used aggregation functions to calculate metrics
- No duplicate rows found
- Missing values were assumed to be absent or already handled

---

## 📈 Metrics Calculated

### 1️⃣ Average Sales per Unit
Average sales was calculated using:
Average Sales = Total Sales / Total Quantity

yaml
Copy code
This metric provides the average revenue earned per unit sold.

---

### 2️⃣ Best Selling Product (by Revenue)
- Grouped data by **Product**
- Summed **Total_Sales**
- Selected the product with maximum revenue

This identifies the product that generated the **highest revenue**, not necessarily the highest units sold.

---

### 3️⃣ Region-wise Best Products

#### 🔹 By Revenue
- Grouped data by **Region and Product**
- Summed **Total_Sales**
- Selected the top product in each region

#### 🔹 By Quantity
- Grouped data by **Region and Product**
- Summed **Quantity**
- Selected the most sold product in each region

This dual analysis distinguishes between:
- **Revenue leaders** (profit-focused)
- **Quantity leaders** (popularity-focused)

---

## 📊 Key Insights
- Best-selling products vary across regions
- A product with lower quantity can still generate higher revenue
- Revenue-based and quantity-based analyses serve different business goals

---

## ✅ Conclusion
The project demonstrates how pandas can be used to perform real-world data analysis. By using multiple metrics, we obtain a clearer and more accurate understanding of sales performance across products and regions.

---

## 📌 Future Enhancements
- Add visualizations (bar charts, pie charts)
- Perform monthly or yearly trend analysis
- Include profit margins for deeper insights