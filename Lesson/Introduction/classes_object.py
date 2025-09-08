class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Good morning, {self.name}")         

Person = Person("Seyi")

Person.greet()