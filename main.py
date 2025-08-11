class bmw:
    def fueltype(self):
        print("\nThe BMW runs on premium unleaded gasoline")
    def maxspeed(self):
        print("The BMW can go 150 miles per hour\n")

class ferrari:
    def fueltype(self):
        print("The Ferrari runs on premium gasoline")
    def maxspeed(self):
        print("The Ferrari can go 210 miles per hour\n")

bmw1 = bmw()
ferrari1 = ferrari()

for car in (bmw1, ferrari1):
    car.fueltype()
    car.maxspeed()