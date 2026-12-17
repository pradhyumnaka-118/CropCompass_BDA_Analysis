import subprocess
import sys
import time

def run_step(step_name, command):
    print(f"\n=========================================================")
    print(f"   RUNNING: {step_name}")
    print(f"=========================================================")
    start_time = time.time()
    result = subprocess.run(command, shell=True)
    elapsed = time.time() - start_time
    
    if result.returncode == 0:
        print(f"✓ {step_name} completed successfully in {elapsed:.2f}s!")
    else:
        print(f"❌ {step_name} failed. Check error log above.")
        sys.exit(1)

if __name__ == "__main__":
    print("🚀 STARTING CROPCOMPASS BIG DATA PIPELINE...")
    
    # Step 1: Preprocessing & Cleaning
    run_step("1. Data Preprocessing & Cleaning", "python3 clean_data.py")
    
    # Step 2: Multi-Format Generation
    run_step("2. Multi-Format Dataset Generation", "python3 convert_datasets.py")
    
    print("\n=========================================================")
    print("🎉 PIPELINE EXECUTION COMPLETE!")
    print("👉 All datasets clean and converted under /cropcompass_data.")
    print("👉 Now open 'cropcompass_analytics.ipynb' to run PySpark & MongoDB queries!")
    print("=========================================================\n")