
"""

- Without @property: person.house()
- With @property: person.house

"""


"""

Expression	Meaning
student.house	Accesses property (getter)
self.house = house	Calls setter
self._house	Actual stored instance attribute

"""

class Student:
    
    def __init__(self, name, house):  # constructor

        if not name:  # same like name == ""
            raise ValueError("Missing name")

        self.name = name
        # self._house = house # No error chack no setter call
        self.house = house # It automatically call - @house.setter and check vaidatiobn

    def __str__(self): 
        return f"{self.name} from {self._house}"

    # Getter
    @property  #It converts a method into a property (attribute-like interface).
    def house(self):
        return self._house

    # Setter 
    @house.setter
    def house(self, house):

        if house not in ["Noida", "Delhi", "Gurgaon"]:
            raise ValueError("Invalid house") 

        self._house = house

# end class

def main():
    student = get_student()
    # student.house = "Jharkhand"   # It automatically call - @house.setter and bThe value "Jharkhand" goes into the house parameter.
    print(student._house)


def get_student():
    name = input("Name? ")
    house = input("House? ")

    student = Student(name, house)
    return student

if __name__ == "__main__":
    main()

