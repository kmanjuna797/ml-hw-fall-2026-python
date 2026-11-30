import sys

import numpy as np
from sklearn.neighbors import KNeighborsRegressor


def read_positive_int(prompt):
    value = int(input(prompt))
    if value <= 0:
        raise ValueError("value must be positive")
    return value


def read_float(prompt):
    return float(input(prompt))


def main():
    try:
        n = read_positive_int("Enter N: ")
        k = read_positive_int("Enter k: ")

        x_train = np.zeros((n, 1))
        y_train = np.zeros(n)
        for i in range(n):
            x_train[i, 0] = read_float(f"Point {i + 1} - x: ")
            y_train[i] = read_float(f"Point {i + 1} - y: ")

        x_query = read_float("Enter X to predict: ")
    except ValueError as e:
        print(f"Error: invalid input ({e})")
        sys.exit(1)

    print(f"Variance of labels: {np.var(y_train)}")

    if k > n:
        print(f"Error: k ({k}) must be less than or equal to N ({n})")
        sys.exit(1)

    model = KNeighborsRegressor(n_neighbors=k)
    model.fit(x_train, y_train)
    y_pred = model.predict(np.array([[x_query]]))[0]
    print(f"Y = {y_pred}")


if __name__ == "__main__":
    main()