import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'age': [22, 38, 26, 35, 28, 2, 40, 19, 30, 45],
    'fare': [7.25, 71.83, 7.92, 53.1, 8.05, 21.07, 31.0, 7.85, 13.0, 26.55],
    'survived': [0, 1, 1, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

# Convert describe output into image
fig, ax = plt.subplots()
ax.axis('tight')
ax.axis('off')

table = ax.table(
    cellText=df.describe().values,
    colLabels=df.describe().columns,
    rowLabels=df.describe().index,
    loc='center'
)

plt.savefig("pandas_output.png")
plt.show()