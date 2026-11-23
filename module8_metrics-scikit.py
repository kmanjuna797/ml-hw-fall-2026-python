import numpy as np
from sklearn.metrics import precision_score, recall_score

n = int(input("Enter N: "))
x = np.zeros(n, dtype=int)
y = np.zeros(n, dtype=int)

for i in range(n):
    x[i] = int(input("x: "))
    y[i] = int(input("y: "))

print("Precision:", round(precision_score(x, y), 2))
print("Recall:", round(recall_score(x, y), 2))