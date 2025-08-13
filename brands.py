class bmw:
    def speed(self):
        print("155 to 200 mph")
    def horsepower(self):
        print("Average BMW have 392 horsepower")
    def mileage(self):
        print(" Mileage of BMW is 18 - 55 mlg")
    def worth(self):
        print("It worth about 46.90 lakh")
 
class ferrari:
  def speed(self):
        print("213 mph")
  def horsepower(self):
        print("Average BMW have 100 to 1,000 horsepower")
  def mileage(self):
        print(" Mileage of Ferrari is 18.38 mlg")
  def worth(self):
        print("It worth about 3.76 to 7.50 Cr ")      

obj_bmw = bmw()
obj_ferrari = ferrari()

for car in (obj_bmw,obj_ferrari):
    car.speed()
    car.horsepower()
    car.mileage()
    car.worth()
   

