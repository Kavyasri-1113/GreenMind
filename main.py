"""
🌿 GreenMind: A Simple Green AI Demonstration
Author: Kavya
Goal: Show how adaptive, sustainable AI training can reduce carbon footprint
"""

# --- Import required libraries ---
import time
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Try importing CodeCarbon for real CO2 tracking
try:
    from codecarbon import EmissionsTracker
    CODECARBON_AVAILABLE = True
except ImportError:
    CODECARBON_AVAILABLE = False
    print("⚠️ CodeCarbon not found, using simulated CO2 tracking.")


# --- Helper function to simulate CO2 emission if CodeCarbon isn't available ---
class SimpleCarbonTracker:
    def __init__(self):
        self.start_time = None
        self.emissions = 0.0

    def start(self):
        self.start_time = time.time()

    def stop(self):
        duration = time.time() - self.start_time
        # Assume 0.000002 kg CO2 per second (simulated)
        self.emissions += duration * 0.000002
        return self.emissions


# --- Step 1: Load dataset ---
print("📦 Loading dataset...")
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42
)

# --- Step 2: Define training function ---
def train_model(C_value=1.0, adaptive=False):
    if CODECARBON_AVAILABLE:
        tracker = EmissionsTracker(output_dir=".", project_name="greenmind")
    else:
        tracker = SimpleCarbonTracker()

    tracker.start()
    start_time = time.time()

    # Train model
    model = LogisticRegression(max_iter=200, C=C_value)
    model.fit(X_train, y_train)

    duration = time.time() - start_time
    emissions = tracker.stop()

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print(f"✅ Training done | Time: {duration:.2f}s | Accuracy: {acc:.4f}")
    return duration, emissions, acc


# --- Step 3: Baseline run ---
print("\n🚀 Running baseline model...")
base_time, base_emission, base_acc = train_model(C_value=1.0)

# --- Step 4: GreenMind Adaptive run ---
print("\n🌿 Running GreenMind adaptive model...")

# Start with normal complexity, then reduce if runtime or emission high
C_value = 1.0
adaptive_reduction = 0

for step in range(3):
    print(f"🔄 Adaptive step {step+1} (C={C_value})")
    t, e, acc = train_model(C_value=C_value, adaptive=True)

    if e > base_emission * 0.8:
        C_value *= 0.7
        adaptive_reduction += 1
        print(f"⚙️ Adjusted model complexity → new C={C_value:.2f} to save energy")
    else:
        break

# --- Step 5: Display comparison results ---
print("\n📊 Summary:")
print(f"Baseline: time={base_time:.2f}s, CO2≈{base_emission:.6f} kg, acc={base_acc:.3f}")
print(f"GreenMind: time={t:.2f}s, CO2≈{e:.6f} kg, acc={acc:.3f}")
print(f"CO2 saved: {(base_emission - e):.6f} kg (~{100*(base_emission - e)/base_emission:.2f}%)")

# --- Step 6: Plot comparison ---
labels = ["Baseline", "GreenMind"]
co2_values = [base_emission, e]
acc_values = [base_acc, acc]

plt.figure(figsize=(6,4))
plt.bar(labels, co2_values, color=["red", "green"])
plt.title("Estimated CO₂ Emission Comparison")
plt.ylabel("CO₂ (kg)")
plt.savefig("co2_comparison.png")
plt.show()

plt.figure(figsize=(6,4))
plt.bar(labels, acc_values, color=["orange", "green"])
plt.title("Accuracy Comparison")
plt.ylabel("Accuracy")
plt.savefig("accuracy_comparison.png")
plt.show()

# --- Step 7: Save summary file ---
with open("greenmind_summary.txt", "w") as f:
    f.write("🌿 GreenMind Project Results\n")
    f.write(f"Baseline: time={base_time:.2f}s, CO2≈{base_emission:.6f} kg, acc={base_acc:.3f}\n")
    f.write(f"GreenMind: time={t:.2f}s, CO2≈{e:.6f} kg, acc={acc:.3f}\n")
    f.write(f"CO2 saved≈{(base_emission - e):.6f} kg ({100*(base_emission - e)/base_emission:.2f}%)\n")

print("\n✅ All done! Results saved as:")
print(" - co2_comparison.png")
print(" - accuracy_comparison.png")
print(" - greenmind_summary.txt")
