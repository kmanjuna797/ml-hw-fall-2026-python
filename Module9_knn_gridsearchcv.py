import numpy as np
from sklearn.model_selection import GridSearchCV, KFold
from sklearn.neighbors import KNeighborsClassifier


def read_data(name):
    n = int(input(f"Enter {name} size: "))
    X = np.zeros((n, 1))
    y = np.zeros(n, dtype=int)
    for i in range(n):
        X[i, 0] = float(input("x: "))
        y[i] = int(input("y: "))
    return X, y


X_train, y_train = read_data("N")
X_test, y_test = read_data("M")

cv = min(5, len(X_train))
max_k = max(1, min(10, len(X_train) - -(-len(X_train) // cv)))
grid = GridSearchCV(KNeighborsClassifier(), {"n_neighbors": range(1, max_k + 1)}, cv=KFold(cv))
grid.fit(X_train, y_train)

print("Best k:", grid.best_params_["n_neighbors"])
print("Test accuracy:", grid.score(X_test, y_test))