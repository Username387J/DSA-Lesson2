class Animal():
    def __init__(self,name,color):
        self.name=name
        self.color=color

    def stateSound(self):
        print("I make a sound.")

    
class Dog(Animal):
    def __init__(self,name,color,skintype):
        Animal.__init__(self,name,color)
        self.skintype=skintype



    def dogsound(self):
        print("Woof")

    
class Cat(Animal):
    def __init__(self,name,breed,color,skintype):
        Animal.__init__(self,name,color)
        self.breed=breed
        self.skintype=skintype


    def catsound(self):
        print("Moew")

cat1= Cat("Cat","Siamese","White","Plain")
cat1.catsound()
cat1.stateSound()


dog1= Dog("Dog","Cream","Doublecoat")
dog1.dogsound()
dog1.stateSound()