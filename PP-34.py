import numpy as np
import matplotlib.pyplot as plt

x= np.array(["c1", "c2", "c3", "c4", "c5"])

y= np.array([80, 100, 62, 76, 92])

print(np.min(y))
print(np.max(y))
print(np.mean(y))
print(np.sum(y))


plt.xlabel("courses")
plt.ylabel("grades")
plt.plot(x, y)
plt.show()

plt.scatter(x,y)
plt.show()

myLabels = ["Bible", "OOP", "Calculus", "English I", "Gateway"]
plt.pie(y, labels=myLabels, shadow=False, startangle=90)
plt.show()

year = np.arange(2011, 2026)
rate = np.array([1.58, 1.57, 1.44, 1.42, 1.38, 1.92, 1.80, 1.65, 1.52, 1.53])
plt.scatter(year,rate)
plt.show()