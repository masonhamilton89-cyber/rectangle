# Mason Hamilton
# CIS110 Rectangle Calculator

class Rectangle:

    def __init__(self, height, width):
        self.height = height
        self.width = width

    def get_perimeter(self):
        return 2 * (self.height + self.width)

    def get_area(self):
        return self.height * self.width

    def print_rectangle(self):
        for i in range(self.height):
            print("* " * self.width)


print("Rectangle Calculator\n")

choice = "y"

while choice.lower() == "y":

    height = int(input("Height: "))
    width = int(input("Width: "))

    rect = Rectangle(height, width)

    print("Perimeter:", rect.get_perimeter())
    print("Area:", rect.get_area())

    rect.print_rectangle()

    print()
    choice = input("Continue? (y/n): ")

print("\nGoodbye!")
