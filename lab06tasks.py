class Body:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def volume(self):
        return self.a * self.b * self.c

    def __sub__(self, other):
        if type(self) != type(other):
            return "Объекты разных классов"
        return self.volume() - other.volume()


class HollowBody(Body):
    def __init__(self, a, b, c, d):
        super().__init__(a, b, c)
        self.d = d

    def volume(self):
        return self.a * self.b * self.c - (self.a - self.d) * (self.b - self.d) * (self.c - self.d)


class SameBodies(Body):
    def __init__(self, a, b, c, amount):
        super().__init__(a, b, c)
        self.amount = amount

    def volume(self):
        return self.a * self.b * self.c * self.amount


if __name__ == "__main__":
    body_1 = Body(2, 4, 2)
    body_2 = HollowBody(2, 4, 2, 1)
    body_3 = SameBodies(2, 4, 2, 3)
    body_4 = Body(2, 4, 1)
    print(body_1.volume(), body_2.volume(), body_3.volume())
    print(body_1 - body_4)
    print(body_1 - body_3)

        