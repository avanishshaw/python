class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            num = self.current
            self.current += 2
            return num
        else:
            raise StopIteration


even_iter = EvenNumbers(20)

for num in even_iter:
    print(num)