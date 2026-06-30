class animal:
    def bark(self):
        print("Dog is Barking")

    def meow(self):
        print("\nCat is Meow")
class dog(animal):
    def eat(self):
        print("Dog is Eating")

class cat(animal):
    def eat(self):
        print("Cat is Eating")

d = dog()
d.bark()
d.eat()

c = cat()
c.meow()
c.eat()