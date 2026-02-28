import streamlit as st
import pandas as pd
import time
import os
import sys
import plotly.express as px
import plotly.graph_objects as go
from ingestion import fetch_weather_data
from processing import process_raw_files

# Page configuration
st.set_page_config(
    page_title="Weather Data Pipeline Dashboard",
    page_icon="⛅",
    layout="wide"
)

# Constants
DATA_FILE = "data/processed/weather_history.csv"

# --- SIDEBAR CONTROLS ---
st.sidebar.title("⚙️ Pipeline Controls")

# 1. City Selection
city_input = st.sidebar.text_input("Enter City Name", value="London")

# 2. Manual Trigger Button
if st.sidebar.button("Fetch Latest Data Now"):
    with st.spinner(f"Fetching weather data for {city_input}..."):
        new_file = fetch_weather_data(city=city_input)
        if new_file:
            st.success("Fetched!")
            process_raw_files()
        else:
            st.error("Failed.")

# 3. Visualization Mode
viz_mode = st.sidebar.radio("Graph Mode", ["Specific City History", "Compare All Cities"], index=1)

# 4. Auto-Refresh Interval
refresh_rate = st.sidebar.slider("Dashboard Refresh Rate (s)", 5, 60, 10)

# --- HELPER FUNCTIONS ---
def get_weather_emoji(description):
    """Maps weather description to an appropriate emoji."""
    desc = description.lower()
    if "clear" in desc or "sun" in desc:
        return "☀️"
    elif "cloud" in desc:
        if "scattered" in desc or "few" in desc:
            return "🌤️"
        return "☁️"
    elif "rain" in desc or "drizzle" in desc:
        return "🌧️"
    elif "thunder" in desc:
        return "⚡"
    elif "snow" in desc:
        return "❄️"
    elif "mist" in desc or "fog" in desc or "haze" in desc:
        return "🌫️"
    else:
        return "🌈"  # Default

def load_data():
    if not os.path.exists(DATA_FILE):
        return None
    try:
        df = pd.read_csv(DATA_FILE)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        # Add Icon Column
        df['icon'] = df['description'].apply(get_weather_emoji)
        return df.sort_values(by='timestamp', ascending=True)
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def create_gauge(value, title, min_val, max_val, color, suffix=""):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={'suffix': suffix, 'font': {'size': 40}},
        title={'text': title, 'font': {'size': 24}},
        gauge={
            'axis': {'range': [min_val, max_val], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': color},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "gray",
        }
    ))
    fig.update_layout(height=200, margin=dict(l=20, r=20, t=50, b=20), paper_bgcolor="rgba(0,0,0,0)")
    return fig

# --- MAIN DASHBOARD ---
st.title(f"⛅ Weather Pipeline Monitor")

# Load Data
df = load_data()

if df is None or df.empty:
    st.info("No data available yet. Fetch first.")
else:
    # Filter Logic
    if viz_mode == "Specific City History":
        filtered_df = df[df['city'].str.lower() == city_input.lower()]
        current_city = city_input
    else:
        filtered_df = df
        current_city = "All Cities"

    if filtered_df.empty:
        st.warning(f"No data for {city_input}.")
    else:
        # --- 1. REAL-TIME HEADER WITH SYMBOL ---
        latest = filtered_df.iloc[-1]
        weather_icon = latest['icon']
        
        # Big Header Card
        st.markdown(f"""
        <div style="background-color: #262730; padding: 20px; border-radius: 10px; margin-bottom: 20px; text-align: center;">
            <h1 style="margin:0; font-size: 3em;">{weather_icon} {latest['temp_celsius']:.1f}°C</h1>
            <h3 style="margin:5px 0 0 0;">{latest['city']} | {latest['description'].title()}</h3>
            <p style="margin:5px 0 0 0; color: gray;">Last Updated: {latest['timestamp']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Gauges Row
        c1, c2, c3 = st.columns(3)
        with c1: st.plotly_chart(create_gauge(latest['temp_celsius'], "Temperature", -10, 50, "#FF4B4B", " °C"), use_container_width=True)
        with c2: st.plotly_chart(create_gauge(latest['humidity'], "Humidity", 0, 100, "#0068C9", " %"), use_container_width=True)
        with c3: st.plotly_chart(create_gauge(latest['pressure'], "Pressure", 950, 1050, "#FFAA00", " hPa"), use_container_width=True)

        # --- 2. PLOTS TABS ---
        tab_static, tab_anim, tab_3d = st.tabs(["Graph", "Animation", "3D View"])
        
        with tab_static:
            # Added hover_data=['icon', 'description'] to show symbol on hover
            fig = px.line(filtered_df, x='timestamp', y='temp_celsius', color='city', markers=True, 
                          title="Temperature History", hover_data=['icon', 'description', 'wind_speed'])
            st.plotly_chart(fig, use_container_width=True)

        with tab_anim:
            # Animation
            anim_df = filtered_df.copy()
            anim_df['time_fmt'] = anim_df['timestamp'].dt.strftime('%H:%M:%S')
            fig_anim = px.scatter(anim_df, x="temp_celsius", y="humidity", animation_frame="time_fmt", 
                                  animation_group="city", size="wind_speed", color="city", hover_name="city",
                                  hover_data=['icon'],
                                  range_x=[-5, 45], range_y=[0, 100], title="Weather Evolution (Click Play ▶️)")
            st.plotly_chart(fig_anim, use_container_width=True)
            
        with tab_3d:
            fig_3d = px.scatter_3d(filtered_df, x='temp_celsius', y='humidity', z='pressure', color='city', 
                                   opacity=0.8, hover_data=['icon'])
            st.plotly_chart(fig_3d, use_container_width=True)

        with st.expander("Full Data Log"):
            # Move icon column to front for visibility
            cols = ['timestamp', 'city', 'icon', 'description', 'temp_celsius', 'humidity', 'wind_speed']
            # Reorder only if columns exist
            display_cols = [c for c in cols if c in df.columns] + [c for c in df.columns if c not in cols]
            st.dataframe(df[display_cols].sort_values(by='timestamp', ascending=False))

time.sleep(refresh_rate)
st.rerun()
