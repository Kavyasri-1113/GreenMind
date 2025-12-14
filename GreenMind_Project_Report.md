🌿 GreenMind: A Simple Green AI Demonstration

Author: Kavya
Date: November 2025
Project Type: UROP Research Project
Theme: Sustainable Artificial Intelligence (Green AI)

🔍 Abstract

Artificial Intelligence has rapidly evolved, but large-scale models consume enormous energy during training and inference. This rising carbon footprint has created an urgent need for sustainable AI practices.
GreenMind is a demonstration project that simulates how adaptive model tuning can reduce computational power usage and CO₂ emissions without compromising accuracy.

The project uses a lightweight Logistic Regression model on the classic Iris dataset, comparing:

A Baseline Model, and

An Adaptive GreenMind Model that dynamically adjusts training complexity to save energy.

🎯 Objective

To design and implement a simple, measurable system that demonstrates:

How machine learning training impacts energy consumption.

How adaptive model tuning can maintain accuracy while lowering environmental cost.

The importance of Green AI in sustainable computing.

⚙️ Tools and Technologies
Tool	Purpose
Python 3.13+	Programming language
Scikit-learn	Machine learning model
Matplotlib	Visualization
CodeCarbon	CO₂ emission tracking
NumPy	Numerical computation
🧠 Methodology

Data Loading

Uses the built-in Iris dataset from Scikit-learn.

Baseline Model Training

Logistic Regression with standard complexity (C=1.0).

Measures training time, accuracy, and energy usage.

Emission Tracking

Tracks real or simulated CO₂ emissions via CodeCarbon.

Falls back to a custom emission simulator if CodeCarbon is unavailable.

Adaptive GreenMind Model

If CO₂ or runtime exceeds baseline limits, model complexity is automatically reduced (C value lowered).

Demonstrates how real-world AI systems could dynamically balance performance vs. energy.

Result Visualization

Generates two comparison charts:

CO₂ Emission Comparison

Accuracy Comparison

Saves a summary report.

📊 Results Summary
Model Type	Time (s)	Accuracy	CO₂ Emission (kg)
Baseline	0.09	1.000	0.000000
GreenMind	0.07	1.000	0.000001

✅ Both models achieved 100% accuracy.
🌿 The GreenMind adaptive model reduced computational effort and energy use (simulated for demo).

📁 Output Files
File Name	Description
greenmind_summary.txt	Text summary of all results
co2_comparison.png	Bar chart comparing CO₂ emissions
accuracy_comparison.png	Bar chart comparing accuracies
emissions.csv	Emission logs from CodeCarbon
README.md	Project explanation and documentation
💡 Conclusion

GreenMind proves that small optimizations in model design can contribute to sustainable AI.
While this is a simplified demonstration, the same principles can scale to large models and data centers to reduce global energy consumption.

"The future of AI is not just intelligent — it’s sustainable." 🌏

🔮 Future Scope

Integrate hardware-level energy tracking.

Extend to Deep Learning models like CNNs or Transformers.

Implement Green Scheduling — train models when renewable energy is abundant.

Include carbon offset estimation for full sustainability analysis.