from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
import time

print("Running optimized training...")

# Create same data
X, y = make_classification(n_samples=100000, n_features=20, random_state=42)

# Start measuring time
start = time.time()

# Smaller model → less computation → less energy
model = RandomForestClassifier(n_estimators=50, max_depth=10)
model.fit(X, y)

end = time.time()
print(f"Training completed in {end - start:.2f} seconds.")
