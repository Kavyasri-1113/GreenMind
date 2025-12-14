from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
import time

print("Running baseline training...")

# Create random data
X, y = make_classification(n_samples=100000, n_features=20, random_state=42)

# Start measuring time
start = time.time()

# A heavy model (uses more energy)
model = RandomForestClassifier(n_estimators=200)
model.fit(X, y)

end = time.time()
print(f"Training completed in {end - start:.2f} seconds.")
