class MyNumbers:
    def __init__(self):
        self.numbers = [10, 20, 30, 40]

    def __iter__(self):
        return iter(self.numbers)


obj = MyNumbers()

for num in obj:
    print(num)