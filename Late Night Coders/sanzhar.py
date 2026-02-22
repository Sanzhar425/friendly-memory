class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __sub__(self, other):
        return Money(self.amount - other.amount)

    def __mul__(self, factor):
        return Money(self.amount * factor)
    
    def __str__(self):
        return f"{self.amount:.2f} ТГ"

money1 = Money(1000)
money2 = Money(500)

print(f"Қосу: {money1 + money2}")
print(f"Азайту: {money1 - money2}")
print(f"Көбейту: (x3): {money2 * 3}")