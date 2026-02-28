<div align="center">

# 🌤️ Real-Time Weather Data Pipeline & Dashboard

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive-3f4f75?logo=plotly&logoColor=white)](https://plotly.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)

An automated, end-to-end data pipeline that fetches live weather data from OpenWeatherAPI, processes it, and serves dynamic, animated insights on a fast & beautiful Streamlit dashboard.

</div>

---

## 📸 Dashboard Preview

> **Note:** Take a screenshot of your live Streamlit dashboard and save it as `dashboard.png` in the root directory to display it here.

![Weather Dashboard](dashboard.png)

## ✨ Impressive Features

- **🚀 Real-Time Ingestion**: Automatically fetches weather metrics (Temperature, Humidity, Pressure, Wind Speed) continuously.
- **⚙️ Automated Processing**: Cleanses raw JSON files into structured, analytics-ready CSV format.
- **📊 Dynamic Visualizations**: Features interactive Plotly maps, 3D scatter plots, and animated temperature progression over time.
- **🎨 Streamlit Dashboard**: A sleek, dark-mode user interface with gauge metrics, live weather emojis, and continuous auto-refresh.

## 📂 Project Structure

```text
├── data/
│   ├── raw/                  # Stored raw JSON responses from OpenWeather
│   └── processed/            # Cleaned & consolidated weather_history.csv
├── plots/                    # Saved static graph outputs (e.g., temperature_trend.png)
├── src/
│   ├── ingestion.py          # API interaction & data fetching
│   ├── processing.py         # Data cleaning & transformation
│   ├── visualization.py      # Plot generation module
│   └── dashboard.py          # Streamlit Interactive App Source
├── .env                      # API Key configuration
├── pipeline.py               # Main orchestration script running the automated pipeline
├── requirements.txt          # Python dependencies
└── README.md                 # You are here!
```

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vansharora156/Creating-a-Data-pipeline-for-Weather-API.git
   cd Creating-a-Data-pipeline-for-Weather-API
   ```

2. **Install the dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the Environment:**
   Update the `.env` file with your [OpenWeatherMap API Key](https://openweathermap.org/api):
   ```env
   OPENWEATHER_API_KEY=your_api_key_here
   ```

## 🚀 Usage

**1. Start the Automated Pipeline**
To start fetching, processing, and saving data automatically in the background, run:
```bash
python pipeline.py
```

**2. Launch the Analytics Dashboard**
To view your data interactively in your browser, open a new terminal and run:
```bash
streamlit run src/dashboard.py
```

## 👨‍💻 Author

Built with ❤️ by [Vansh Arora (vansharora156)](https://github.com/vansharora156)

---
*Feel free to star ⭐ this repository if you find it helpful!*
