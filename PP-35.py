import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('grades.csv', delimiter=',', skiprows=1, dtype=str)

course = data[:,0]
grades = data[:,1].astype(float)

plt.plot(course, grades)
plt.scatter(course, grades)
plt.show()