import pandas as pd
import matplotlib.pyplot as plt
import os

PROCESSED_FILE = "data/processed/weather_history.csv"
PLOT_DIR = "plots"

def generate_visualizations():
    if not os.path.exists(PROCESSED_FILE):
        print("No processed data found to visualize.")
        return

    try:
        df = pd.read_csv(PROCESSED_FILE)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        if df.empty:
            print("dataset is empty")
            return

        plt.figure(figsize=(10, 6))
        
        # Plot 1: Temperature Trend with Rolling Mean
        plt.plot(df['timestamp'], df['temp_celsius'], label='Temperature (°C)', marker='o', linestyle='-', alpha=0.6)
        if 'temp_rolling_mean' in df.columns:
            plt.plot(df['timestamp'], df['temp_rolling_mean'], label='Rolling Mean (3-point)', linestyle='--', color='red')
            
        plt.title('Real-time Temperature Monitoring')
        plt.xlabel('Time')
        plt.ylabel('Temperature (°C)')
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        output_path = os.path.join(PLOT_DIR, "temperature_trend.png")
        plt.savefig(output_path)
        print(f"Visualization saved to {output_path}")
        plt.close()

    except Exception as e:
        print(f"Error generating visualization: {e}")

if __name__ == "__main__":
    generate_visualizations()
