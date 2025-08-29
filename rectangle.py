class Rectangle:
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def perimeter(self):
        return 2 * (self.height + self.width)

    def area(self):
        return self.height * self.width

    def draw(self):
        for row in range(self.height):
            if row == 0 or row == self.height - 1:
                # Top and bottom border
                print("*" * self.width)
            else:
                # Middle rows (only edges are stars)
                print("*" + " " * (self.width - 2) + "*")


def main():
    print("Rectangle Calculator")
    while True:
        try:
            height = int(input("Height: "))
            width = int(input("Width: "))
        except ValueError:
            print("Please enter valid integers for height and width.")
            continue

        rect = Rectangle(height, width)

        print(f"Perimeter: {rect.perimeter()}")
        print(f"Area: {rect.area()}")
        rect.draw()

        choice = input("Continue? (y/n): ").lower()
        if choice != "y":
            break


if __name__ == "__main__":
    main()
