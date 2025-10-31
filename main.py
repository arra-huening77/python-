class Car:
    def __init__(self,name, wheels):
        self.name= name
        self.wheels= wheels

    def drive(self):
        print(f'{self.name} is driving')
        print(f'{self.name} has {self.wheels}')


lambo = Car("labmo", 4) 
lambo.drive()


prorshe= Car("porsche", 4)
prorshe.drive()
        