class Student:
    def __init__(self,name,age,major):
        self.name = name
        self.age = age
        self.major = major

    def introduce(self):
        print(f"i'm {self.name}, {self.age} years old, my major is {self.major}")


def main():
    serena = Student("serena","23","computer")
    karry = Student("karry","27","actor")
    liam = Student("liam","21","performance")

    serena.introduce()
    karry.introduce()
    liam.introduce()

if __name__ == "__main__":
    main()
