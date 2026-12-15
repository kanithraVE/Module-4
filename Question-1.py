class cse:
    def mech(self, r):
        area = 3.14 * r * r
        print("Area of circle:", area)

radius = float(input("Enter radius: "))
obj = cse()
obj.mech(radius)
