class DiscountCalculator:
    def calculate(self, kind, value):
        if kind == "REGULAR":
            return value * 0.05
        elif kind == "VIP":
            return value * 0.20
        elif kind == "CHRISTMAS":
            return value * 0.15
        else:
            return 0


if __name__ == "__main__":
    calculator = DiscountCalculator()
    value = 200.0

    for kind in ["REGULAR", "VIP", "CHRISTMAS"]:
        discount = calculator.calculate(kind, value)
        print(f"{kind}: discount of $ {discount:.2f}, total $ {value - discount:.2f}")
