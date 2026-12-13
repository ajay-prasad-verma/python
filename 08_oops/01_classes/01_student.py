
class Student:
    
    def __init__(self, name, house):  # constructor

        if not name:  # same like name == ""
            raise ValueError("Missing name")

        if house not in ["Noida", "Delhi", "Gurgaon"]:
            raise ValueError("Invalid house")
            
        self.name = name
        self.house = house

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    name = input("Name? ")
    house = input("House? ")

    student = Student(name, house)
    return student


main()