class User:
    #hidden variable
    __password="3jf91"
    def __init__(self,name,email,username):
        self.name=name
        self.email=email
        self.username=username

    def getpswd(self):
        print(self.__password)
u1=User("John","john256@gmail.com","johne")
print(u1.name)
print(u1.email)
print(u1.username)
#when tuple issue it means i forgot to declare class for object
#print(u1.__password) cant access hidden variable directly with the object
u1.getpswd() #only with the function of a class you could access it
