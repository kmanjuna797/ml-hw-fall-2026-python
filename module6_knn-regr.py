import numpy as np


class KNNRegressor:

    def __init__(self, n_points):
        self.x = np.zeros(n_points, dtype=float)  
        self.y = np.zeros(n_points, dtype=float)
        self.size = 0

    def add_point(self, x, y):
        self.x[self.size] = x
        self.y[self.size] = y
        self.size += 1

    def predict(self, query, k):
        if k > self.size:
            raise ValueError(f"k ({k}) must be less than or equal to N.")
        distances = np.abs(self.x - query)
        nearest = np.argsort(distances, kind="stable")[:k]
        return float(np.mean(self.y[nearest]))


def read_positive_int(prompt):
    raw = input(prompt).strip()
    try:
        value = int(raw)
    except ValueError:
        raise ValueError(f"'{raw}' is not a valid integer.")
    if value <= 0:
        raise ValueError(f"{value} is not a positive integer.")
    return value


def read_real(prompt):
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        raise ValueError(f"'{raw}' is not a valid real number.")


def main():
    try:
        n = read_positive_int("Enter N: ")
        k = read_positive_int("Enter k: ")

        model = KNNRegressor(n)
        for i in range(1, n + 1):
            x = read_real(f"Point {i} - enter x: ")
            y = read_real(f"Point {i} - enter y: ")
            model.add_point(x, y)

        query = read_real("Enter X: ")

        if k > n:
            print(f"Error: k ({k}) must be less than or equal to N ({n}).")
            return

        print(f"Y = {model.predict(query, k)}")
    except ValueError as err:
        print(f"Error: {err}")
    except EOFError:
        print("Error: unexpected end of input.")


if __name__ == "__main__":
    main()