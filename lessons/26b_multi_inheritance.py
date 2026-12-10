# multiple inheritance = inherit from more than one parent class. C(A, B)
# multilevel inheritance = inherit from a parent which inherits from another parent. C(B) <- B(A) <- A
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f'The {self.name} is eating')

    def sleepy(self):
        print(f'The {self.name} is sleeping')

class Prey(Animal):
    def flee(self):
        print(f'The {self.name} is fleeing')

class Predator(Animal):
    def hunt(self):
        print(f'The {self.name} is hunting')

class Rabit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabit('rabbit')
hawk = Hawk('hawk')
fish = Fish('fish')

rabbit.eat()
rabbit.flee()
rabbit.sleepy()

hawk.eat()
hawk.sleepy()
hawk.hunt()

fish.eat()
fish.sleepy()
fish.flee()
fish.hunt()