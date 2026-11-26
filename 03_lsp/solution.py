class Bird:
    def eat(self):
        return "eating"


class FlyingBird(Bird):
    def fly(self):
        return "flying"


class Duck(FlyingBird):
    def eat(self):
        return "Duck eating"

    def fly(self):
        return "Duck flying"


class Penguin(Bird):
    def eat(self):
        return "Penguin eating fish"


def feed(bird):
    print(bird.eat())


def make_fly(bird):
    print(bird.fly())


if __name__ == "__main__":
    for bird in [Duck(), Penguin()]:
        feed(bird)

    make_fly(Duck())
