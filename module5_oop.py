class NumberCollection:

    def __init__(self, n):
        self.n = n
        self.numbers = []  # data initialization

    def add(self, value):
        self.numbers.append(value)

    def find(self, x):
        for i, value in enumerate(self.numbers, start=1):
            if value == x:
                return i
        return -1


def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter an integer.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    n = read_positive_int("Enter N (positive integer): ")
    collection = NumberCollection(n)
    for i in range(1, n + 1):
        collection.add(read_int(f"Enter number {i} of {n}: "))
    x = read_int("Enter X: ")
    print(collection.find(x))


if __name__ == "__main__":
    main()
