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
