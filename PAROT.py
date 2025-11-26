class parrot :
    def __init__(self, name,color):
        self.name = name
        self.color = color

    def sing(self):
      print(f"{self.name} is singing")
    def dance(self):
      print(f"{self.name} is dancing")

parrot1 = parrot("Polly","green")
parrot1.sing()
parrot1.dance()
parrot1 = parrot("mooly","GO TOUCH GRASS")
parrot1.sing()
parrot1.dance()