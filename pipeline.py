import time
import subprocess
import sys
import os

# Main orchestrator for the pipeline
def run_pipeline():
    print("Starting Weather Data Pipeline...")
    
    # Ensure directories exist
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('plots', exist_ok=True)

    try:
        while True:
            print("\n--- Pipeline Cycle Start ---")
            
            # Step 1: Ingestion
            print("[1/4] Running Ingestion...")
            subprocess.run([sys.executable, "src/ingestion.py"], check=False) 
            # Note: ingestion.py is currently set to loop forever. 
            # For pipeline orchestration, we should modify ingestion.py to fetch ONCE per run 
            # or run the loop here.
            # Let's modify ingestion.py logic slightly via import or assume it runs once if we call fetch_weather_data
            
            # Ideally, we import the functions directly to avoid subprocess overhead for simple scripts
            # But specific to request "develop as pipeline", modular execution is good.
            
            # Step 2: Processing (Cleaning, Transformation, Stats)
            print("[2/4] Running Processing...")
            subprocess.run([sys.executable, "src/processing.py"], check=True)

            # Step 3: Visualization
            print("[3/4] Running Visualization...")
            subprocess.run([sys.executable, "src/visualization.py"], check=True)
            
            print("--- Pipeline Cycle Complete. Sleeping for 60 seconds ---")
            time.sleep(60)

    except KeyboardInterrupt:
        print("Pipeline stopped by user.")

if __name__ == "__main__":
    # We need to make sure ingestion.py runs once, not loops forever, for this orchestrator to work.
    # I will patch ingestion.py to have a 'run_once' mode or just import it.
    
    # Better approach for this script: Import and call functions directly
    try:
        from src.ingestion import fetch_weather_data
        from src.processing import process_raw_files
        from src.visualization import generate_visualizations
        
        while True:
            print(f"\n[{time.ctime()}] Executing Pipeline...")
            
            # 1. Ingest
            new_file = fetch_weather_data()
            if new_file: 
                # 2. Process
                df = process_raw_files()
                
                # 3. Visualize
                if df is not None:
                    generate_visualizations()
            
            print("Sleeping for 10 minutes...")
            time.sleep(600) 
            
    except ImportError:
        print("Error importing modules. Ensure src/ is in python path.")
    except KeyboardInterrupt:
        print("Pipeline stopped.")
