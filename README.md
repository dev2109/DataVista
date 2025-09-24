# Cleanlytics: Data Analytics Dashboard SaaS

## Overview
**Cleanlytics** is a dynamic web-based data analytics platform built with **Python**, **Flask**, and **pandas**. It allows users to upload datasets (CSV, Excel, JSON), clean the data, visualize it interactively, and download cleaned datasets. Perfect for transforming raw data into actionable insights without coding.

## Features
- Upload CSV, Excel, or JSON datasets
- View **summary statistics** (mean, median, std, min, max)
- **Data cleaning tools**: drop missing values, fill nulls, remove duplicates
- **Interactive charts**: histogram, bar, line, scatter
- Download cleaned dataset for offline use
- Fully **dynamic and dataset-agnostic**

## Tech Stack
- **Backend:** Python, Flask  
- **Data Handling:** pandas, openpyxl  
- **Visualization:** Plotly  
- **Frontend:** HTML, Bootstrap  

## Project Structure

data-analytics-saas/
│── app.py # Flask backend
│── requirements.txt # Python dependencies
│── templates/
│ ├── index.html # Upload page
│ ├── dashboard.html # Dashboard page with stats & charts
│── uploads/ # Folder to store uploaded files



1.Clone 
git clone <your-repo-url>
cd data-analytics-saas

2.Create a virtual environment:
bash
Copy code
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

3.Install dependencies:
bash
Copy code
pip install -r requirements.txt

4.Run the app:
bash
Copy code
python app.py

5.Open your browser at http://127.0.0.1:5000

