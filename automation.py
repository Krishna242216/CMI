import pandas as pd
from datetime import datetime
import os

with open(r"C:\Users\MM3815\Documents\test_log.txt", "a", encoding="utf-8") as f:
    f.write("✅ Python was actually triggered\n")

# === Config ===
month_tag = datetime.today().strftime("%m/01/%Y")
unzipped_folder = r"C:\Users\MM3815\Documents\unzipped content"
master_file = r"C:\Users\MM3815\Documents\AIQ_Dump.xlsx"
log_file = r"C:\Users\MM3815\Documents\python_pad_log.txt"
backup_file = r"C:\Users\MM3815\Documents\debug.xlsx"

# === Start Logging ===
with open(log_file, "a", encoding="utf-8") as log:
    log.write(f"\n🟢 Script triggered at {datetime.now()}\n")

# === Step 1: Read from unzipped .csv file ===
new_data = pd.DataFrame()
unzipped_files = os.listdir(unzipped_folder)

with open(log_file, "a", encoding="utf-8") as log:
    log.write(f"📁 Found {len(unzipped_files)} file(s) in unzipped folder\n")

for filename in unzipped_files:
    if filename.lower().endswith(".csv"):
        new_file_path = os.path.join(unzipped_folder, filename)
        try:
            new_data = pd.read_csv(new_file_path)
            new_data.insert(1, "Month", month_tag)
            with open(log_file, "a", encoding="utf-8") as log:
                log.write(f"✅ Loaded {len(new_data)} rows from {filename}\n")
        except Exception as e:
            with open(log_file, "a", encoding="utf-8") as log:
                log.write(f"❌ Failed to read {filename}: {e}\n")
        break
else:
    with open(log_file, "a",encoding="utf-8") as log:
        log.write("❌ No .csv file found in unzipped folder\n")

# === Step 2: Read master file ===
if os.path.exists(master_file):
    try:
        master_data = pd.read_excel(master_file, engine='openpyxl')
        master_data = master_data[master_data["Month"] != month_tag]
        with open(log_file, "a", encoding="utf-8") as log:
            log.write(f"✅ Master file loaded with {len(master_data)} remaining rows after filtering {month_tag}\n")
    except Exception as e:
        master_data = pd.DataFrame()
        with open(log_file, "a", encoding="utf-8") as log:
            log.write(f"❌ Error reading master file: {e}\n")
else:
    master_data = pd.DataFrame()
    with open(log_file, "a", encoding="utf-8") as log:
        log.write("⚠️ Master file not found — starting fresh\n")

# === Step 3: Merge and Save ===
final_data = pd.concat([master_data, new_data], ignore_index=True)

with open(log_file, "a", encoding="utf-8") as log:
    log.write(f"📊 Final merged rows: {len(final_data)} | New rows: {len(new_data)}\n")

try:
    final_data.to_excel(master_file, index=False, engine='openpyxl')
    with open(log_file, "a", encoding="utf-8") as log:
        log.write("✅ Successfully wrote to master file\n")
except Exception as e:
    with open(log_file, "a", encoding="utf-8") as log:
        log.write(f"❌ Error writing to master file: {e}\n")
    final_data.to_excel(backup_file, index=False, engine='openpyxl')
    with open(log_file, "a", encoding="utf-8") as log:
        log.write(f"📁 Backup written to {backup_file}\n")
