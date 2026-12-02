import numpy as np

grades = np.array([85, 90, 78, 95])
print("\n",grades)

matrix = np.array([[1, 2],[3, 4]])
print("\n",matrix)

print(grades.size)
print(grades.shape)
print(grades.ndim)
print(grades.dtype)

print(matrix.size)
print(matrix.shape)
print(matrix.ndim)
print(matrix.dtype)

print(np.mean(grades))
print(np.min(grades))
print(np.max(grades))
print(np.median(grades))
print(np.sum(grades))
print(np.std(grades))

print(grades[grades >= 90])
print(np.sum(grades >= 80))
result = np.where(grades >= 80, "PASS", "FAIL")
print(result)









