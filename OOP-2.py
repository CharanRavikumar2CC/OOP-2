class Circle:
    def calc(self):
        r = 10
        area = 3.14 * r * r
        perimeter = 2 * 3.14 * r
        print("Area =", area)
        print("Perimeter =", perimeter)

obj = Circle()
obj.calc()