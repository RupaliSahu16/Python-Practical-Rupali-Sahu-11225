
import numpy as np

data = np.random.randint(10, 100, 120)

matrix = data.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)

print("===== DATA ANALYZER =====")
print("\n30 Days Data:")
print(matrix)

print("\nWeekly Data:")
print(weekly)

print("\nRow-wise Sum:")
print(np.sum(matrix, axis=1))

print("\nRow-wise Mean:")
print(np.mean(matrix, axis=1))

print("\nRow-wise Standard Deviation:")
print(np.std(matrix, axis=1))

print("\nColumn-wise Sum:")
print(np.sum(matrix, axis=0))

print("\nColumn-wise Mean:")
print(np.mean(matrix, axis=0))

print("\nColumn-wise Standard Deviation:")
print(np.std(matrix, axis=0))

print("\nMaximum Value Position in Each Store:")
print(np.argmax(matrix, axis=0))

print("\nFirst Week Data:")
print(weekly[0])

print("\nFirst Store Data:")
print(matrix[:, 0])

limit = np.percentile(matrix, 90)
outliers = matrix[matrix > limit]

print("\nValues Above 90th Percentile:")
print(outliers)

normalized = matrix / matrix.max(axis=0) * 100

print("\nNormalized Data:")
print(normalized)

converted = matrix * 1.8 + 32

print("\nConverted Values:")
print(converted)

new_data = matrix.astype(float)
new_data[0, 0] = np.nan
new_data[5, 2] = np.nan

medians = np.nanmedian(new_data, axis=0)

for i in range(4):
    new_data[np.isnan(new_data[:, i]), i] = medians[i]

print("\nData After Replacing Missing Values:")
print(new_data)

print("\nAnalysis completed! Data looks good hehe.")
