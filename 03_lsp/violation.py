class Bird:
    def fly(self):
        return "flying"


class Duck(Bird):
    def fly(self):
        return "Duck flying"


class Penguin(Bird):
    def fly(self):
        raise NotImplementedError("Penguins can't fly")


def make_bird_fly(bird):
    print(bird.fly())


if __name__ == "__main__":
    make_bird_fly(Duck())

    try:
        make_bird_fly(Penguin())
    except NotImplementedError as error:
        print(f"Error: {error}")
