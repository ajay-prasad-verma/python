
class Student:
    
    def __init__(self, name, house, patronus):  # constructor

        if not name:  # same like name == ""
            raise ValueError("Missing name")

        if house not in ["Noida", "Delhi", "Gurgaon"]:  # same like includes
            raise ValueError("Invalid house") 
            
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self): # special method alwatys take one arguents 'self' and python automatically called this method, to print your object as string
        return f"{self.name} is from {self.house}"

    def charm(self):
        match self.patronus:
            case "Stag":
                return "Horse"
            case "Otter":
                return "Cow"
            case "Jack":
                return "Donky"
            case _:
                return "Oops"

# end class

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")
    print(student)
    # print(type(student))
    print("Expecto Patronum!")
    print(student.charm())


def get_student():
    name = input("Name? ")
    house = input("House? ")
    patronus = input("patronus? ")

    student = Student(name, house, patronus)
    return student


main()