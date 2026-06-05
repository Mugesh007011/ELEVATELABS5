import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Dataset
data = {
    'sex': ['male', 'female', 'female', 'female', 'male', 'male', 'male', 'female', 'male', 'female'],
    'survived': [0, 1, 1, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

# Countplot
sns.countplot(x='sex', hue='survived', data=df)

plt.title("Survival by Gender")

plt.savefig("seaborn_output.png")
plt.show()