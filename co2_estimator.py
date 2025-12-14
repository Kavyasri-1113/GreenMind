import pandas as pd
import os

# --- Step 1: Locate CSV file ---
csv_files = [f for f in os.listdir() if f.startswith("PwrData_") and f.endswith(".csv")]
if not csv_files:
    print("❌ No 'PwrData_*.csv' file found in this folder.")
    exit()

file_path = csv_files[0]
print(f"\n📂 Using data file: {file_path}")

# --- Step 2: Load and clean ---
data = pd.read_csv(file_path)
data.columns = data.columns.str.strip()

# --- Step 3: Keep only numeric columns, convert text if needed ---
for col in [
    "Cumulative Processor Energy_0(Joules)",
    "Cumulative DRAM Energy_0(Joules)",
    "Cumulative GT Energy_0(Joules)"
]:
    if col in data.columns:
        data[col] = pd.to_numeric(data[col], errors="coerce")

# --- Step 4: Drop all rows that are completely empty ---
data = data.dropna(how="all")

# --- Step 5: Find last valid numeric values ---
cpu_energy = data["Cumulative Processor Energy_0(Joules)"].dropna().iloc[-1]
dram_energy = data["Cumulative DRAM Energy_0(Joules)"].dropna().iloc[-1]
gpu_energy = data["Cumulative GT Energy_0(Joules)"].dropna().iloc[-1]

# --- Step 6: Compute total energy and CO₂ ---
total_energy = cpu_energy + dram_energy + gpu_energy
co2_kg = total_energy * 2.78e-7  # global average conversion

# --- Step 7: Print report ---
print("\n🌿 GreenMind Real CO₂ Emission Report 🌿")
print(f"🧠 CPU Energy Used     : {cpu_energy:.3f} Joules")
print(f"💾 DRAM Energy Used    : {dram_energy:.3f} Joules")
print(f"🎮 GPU Energy Used     : {gpu_energy:.3f} Joules")
print(f"⚡ Total Energy Used   : {total_energy:.3f} Joules")
print(f"🌍 Estimated CO₂ Emission: {co2_kg:.9f} kg")

# --- Step 8: Save report ---
with open("greenmind_real_emission.txt", "w", encoding="utf-8") as f:
    f.write("🌿 GreenMind Real CO₂ Emission Report\n")
    f.write(f"CPU Energy (J): {cpu_energy:.3f}\n")
    f.write(f"DRAM Energy (J): {dram_energy:.3f}\n")
    f.write(f"GPU Energy (J): {gpu_energy:.3f}\n")
    f.write(f"Total Energy (J): {total_energy:.3f}\n")
    f.write(f"Estimated CO₂ (kg): {co2_kg:.9f}\n")

print("\n✅ Emission report saved as 'greenmind_real_emission.txt'")
