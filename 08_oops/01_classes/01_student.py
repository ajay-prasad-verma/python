
class Student:
    
    def __init__(self, name, house):  # constructor

        if not name:  # same like name == ""
            raise ValueError("Missing name")

        if house not in ["Noida", "Delhi", "Gurgaon"]:  # same like includes
            raise ValueError("Invalid house") 
            
        self.name = name
        self.house = house

    def __str__(self): # special method alwatys take one arguents 'self' and python automatically called this function, to print your object as string
        return f"{self.name} is from {self.house}"

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")
    print(student)
    print(type(student))


def get_student():
    name = input("Name? ")
    house = input("House? ")

    student = Student(name, house)
    return student


main()