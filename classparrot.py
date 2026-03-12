class parrot:
    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = parrot("Blu", 10)

print("My name is", blu.name)
print("My age is", blu.age)