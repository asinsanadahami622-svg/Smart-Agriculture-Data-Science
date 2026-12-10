
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load prepared data
df = pd.read_csv("data/prepared_data.csv")

# Calculate correlation
correlation = df.corr()

print("CORRELATION MATRIX")
print("------------------")
print(correlation)

# Create heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Smart Agriculture - Correlation Analysis")

plt.savefig("data/correlation_heatmap.png")

plt.show()

print("\nCORRELATION ANALYSIS COMPLETED!")
