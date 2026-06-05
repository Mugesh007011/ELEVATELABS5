import matplotlib.pyplot as plt
import pandas as pd

# Dataset
data = {
    'age': [22, 38, 26, 35, 28, 2, 40, 19, 30, 45]
}

df = pd.DataFrame(data)

# Histogram
plt.hist(df['age'])

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")

plt.savefig("matplotlib_output.png")
plt.show()