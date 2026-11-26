from abc import ABC, abstractmethod


class Discount(ABC):
    @abstractmethod
    def calculate(self, value):
        pass


class RegularDiscount(Discount):
    def calculate(self, value):
        return value * 0.05


class VipDiscount(Discount):
    def calculate(self, value):
        return value * 0.20


class ChristmasDiscount(Discount):
    def calculate(self, value):
        return value * 0.15


class DiscountCalculator:
    def calculate(self, discount, value):
        return discount.calculate(value)


# new discount added without touching any of the classes above
class BlackFridayDiscount(Discount):
    def calculate(self, value):
        return value * 0.40


if __name__ == "__main__":
    calculator = DiscountCalculator()
    value = 200.0

    discounts = [RegularDiscount(), VipDiscount(), ChristmasDiscount(), BlackFridayDiscount()]

    for discount in discounts:
        amount = calculator.calculate(discount, value)
        print(f"{type(discount).__name__}: discount of $ {amount:.2f}, total $ {value - amount:.2f}")
