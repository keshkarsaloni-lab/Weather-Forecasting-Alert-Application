###  🌦 Weather Forecast & Alert Application

A Python-based Weather Forecast & Alert Application that fetches real-time weather data using the OpenWeatherMap API, analyzes weather conditions, generates intelligent alerts, visualizes weather insights, and stores historical weather reports.

This project demonstrates API integration, automation logic, data visualization, dashboard development, and CSV report generation using Python.

---

### 📌 Project Overview

This application allows users to:

- Enter a city name
- Fetch live weather data
- View current temperature, humidity, and weather conditions
- Generate weather alerts
- Analyze weather conditions
- Visualize weather data using charts
- Save weather reports into CSV format
- View results using a Streamlit dashboard

---

### ❗ Problem Statement

Weather conditions can change rapidly and affect:

- travelers
- logistics companies
- farmers
- event planners
- delivery services
- daily commuters

Manual weather monitoring is inefficient.

This project automates weather monitoring and alert generation using live weather APIs and intelligent threshold-based analysis.

---

### 🏭 Industry Relevance

This project demonstrates concepts used in:

- Weather Monitoring Systems
- Smart City Applications
- IoT Monitoring Platforms
- Logistics & Transportation Systems
- Agriculture Monitoring
- Data Analytics Dashboards
- Automation Systems

---

### ✨ Features

## ✅ Live Weather API Integration
- Fetches real-time weather data

## ✅ Weather Alerts
- High temperature alert
- High humidity alert
- Rain alert
- Storm warning
- Strong wind alert

## ✅ Weather Insights
- Intelligent weather analysis
- Weather recommendations

## ✅ Data Visualization
- Temperature and humidity charts using Matplotlib

## ✅ CSV Report Generation
- Saves weather history automatically

## ✅ Streamlit Dashboard
- Interactive browser-based weather dashboard

## ✅ Error Handling
- Handles invalid API keys and invalid city names

---

### 🛠 Tech Stack

## Programming Language
- Python

## Libraries Used
- requests
- pandas
- matplotlib
- streamlit

## API Used
- OpenWeatherMap API

---

```

### 📂 Folder Structure

Weather-Forecast-Alert-Application/
│
├── charts/
│   ├── Bengaluru_weather_chart.png
│   ├── Delhi_weather_chart.png
│   ├── Mumbai_weather_chart.png
│   └── Pune_weather_chart.png
│
├── data/
│   └── weather_history.csv
│
├── reports/
│
├── screenshots/
│   ├── city_input.png
│   ├── homepage_ui.png
│   └── weather_report.png
│
├── src/
│   ├── main.py
│   ├── weather_api.py
│   ├── alert_system.py
│   ├── forecast_analysis.py
│   ├── visualization.py
│   ├── report_generator.py
│   ├── dashboard.py
│   └── config.py
│
├── README.md
├── requirements.txt
└── .gitignore

```

---

### 🔑 API Setup Instructions

## Step 1
Create account on OpenWeatherMap:

https://openweathermap.org/

---

## Step 2
Generate API key from dashboard.

---

## Step 3
Open:

```python
src/config.py
```

Replace:

```python
API_KEY = "YOUR_API_KEY_HERE"
```

with your real API key.

---

### ▶ How To Run Project

## Step 1 — Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## Step 2 — Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## Step 3 — Run Console Application

```bash
python src/main.py
```

---

## Step 4 — Run Streamlit Dashboard

```bash
streamlit run src/dashboard.py
```

---

### 📊 Sample Output

```text
====== WEATHER REPORT ======

City: Bengaluru
Temperature: 30.03°C
Humidity: 49%
Condition: Clouds
Description: few clouds
Wind Speed: 7.15 m/s

====== WEATHER ALERTS ======

✅ No weather alerts

====== WEATHER INSIGHTS ======

☀ Warm weather conditions.
🌫 Moderate humidity levels.
☁ Cloudy weather expected.
```

---

### 📈 Generated Outputs

The application automatically generates:

- Weather charts
- CSV reports
- Weather alerts
- Dashboard outputs

---

### 📸 Screenshots


## 🏠 Homepage UI

![Homepage UI](screenshots/homepage_ui.png)

---

## 🔍 City Input

![City Input](screenshots/city_input.png)

---

## 🌦 Weather Report Output

![Weather Report](screenshots/weather_report.png)

---

## 📊 Weather Charts

### Bengaluru Weather Chart

![Bengaluru Chart](charts/Bengaluru_weather_chart.png)

### Delhi Weather Chart

![Delhi Chart](charts/Delhi_weather_chart.png)

### Mumbai Weather Chart

![Mumbai Chart](charts/Mumbai_weather_chart.png)

### Pune Weather Chart

![Pune Chart](charts/Pune_weather_chart.png)


---

### 📄 CSV Report Example


```text
Date,City,Temperature,Humidity,Condition
2026-05-07 19:12:23,Delhi,29.05,42,Clear
2026-05-07 19:13:04,Pune,31.89,24,Clouds
```

---

### 🧠 Learning Outcomes

Through this project, I learned:

- Python programming
- API integration
- JSON handling
- automation logic
- alert generation systems
- data visualization
- CSV report generation
- Streamlit dashboard development
- modular project structure
- GitHub project organization

---

### 🚀 Future Improvements

Possible future enhancements:

- 7-day weather forecast
- email alerts
- SMS notifications
- database integration
- cloud deployment
- machine learning weather prediction
- mobile app integration

---

### 👨‍💻 Author

Saloni Keshkar

---