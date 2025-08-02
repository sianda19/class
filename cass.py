


class Pet:
  def __init__(self, name, age,dogtype,enerygleve):
    self.name = name
    self.age = age
    self.dogtype = dogtype
    self.eneryeve = enerygleve

  def pay(self):
     print(self.eneryeve -1)

  def eat(self):
     print( self.eneryeve+1)

  def petinfo(self):
      print(self.name,
    self.age ,
    self.dogtype,
    self.eneryeve)

p1 = Pet("pet1","dog", 36,6)


p1.pay()
p1.eat()
p1.petinfo()



class Pet:
    def __init__(self, name, dogtype, age, energy_level):
        self.name = name
        self.dogtype = dogtype
        self.age = age
        self.energy = energy_level

    def play(self):
        self.energy -= 1
        print(f"{self.name} played. Energy now: {self.energy}")

    def eat(self):
        self.energy += 1
        print(f"{self.name} ate food. Energy now: {self.energy}")

    def pet_info(self):
        print("Pet Info:")
        print("Name:", self.name)
        print("Type:", self.dogtype)
        print("Age:", self.age)
        print("Energy Level:", self.energy)


# Create a pet
p1 = Pet("Buddy", "Dog", 5, 10)

# Actions
p1.play()
p1.eat()
p1.pet_info()

