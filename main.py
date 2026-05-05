#inheritance
#Parent and child class
class Car():
    def __init__(self,brand,model,fuel,color):
        self.brand=brand
        self.model=model
        self.fuel=fuel
        self.color=color

    def getColor(self):
        print(self.color)

    def setColor(self,newColor):
        self.color=newColor
        print(self.color)
    
    def showCar(self):
        print("Car-{} - {}, Fuel Type - {}, Color- {}".format(self.brand,self.model,self.fuel,self.color))
    
    #child class
class SUV(Car):
    def __init__(self,brand,model,fuel,color,turbo,transmission):
        Car.__init__(self,brand,model,fuel,color)
        self.turbo=turbo
        self.transmission=transmission

    def showCar(self):
        print("Car-{}-{}.Fuel Type - {}, Color - {}, Turbo- {}, Transmission- {}".format(self.brand,self.model,self.fuel,self.color,self.turbo,self.transmission))

audiQ3= SUV("Audi","Q3","Diesel","White","Automatic",True)
audiQ3.showCar()
audiQ3.getColor()
audiQ3.setColor("red")
audiQ3.showCar()

honda= SUV("Honda","G6","Petrol","Black","Automatic",False)
honda.showCar()
honda.getColor()
honda.setColor("Orange")
honda.showCar()

toyota= SUV("Toyota","T2","Petrol","Purple","Automatic",True)
toyota.showCar()
toyota.getColor()
toyota.setColor("grey")
toyota.showCar()