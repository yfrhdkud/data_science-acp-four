import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("Tips Dataset.csv")
data = df.select_dtypes(include="number")

print(df.head(10))
print(df.info())
print(df.describe())

sns.pairplot(df)
sns.displot(df)
sns.displot(df, x="total_bill", kind="kde", fill=True)
plt.show()
sns.heatmap(data)
plt.show()
#x = np.array([2019,2020,2021,2022,2023])
#y = np.array([12930,135672,2144363,1243565,2487242])
#y2 = np.array([0,0,0,1351235,2350985])
#y3 = np.array([0,72,10023,130984,1398474])

#plt.plot(x,y)
#plt.plot(x,y2)
#plt.plot(x,y3)
#plt.show()