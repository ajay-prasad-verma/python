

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

    @classmethod
    def get(cls):
        name = input("Name? ")
        house = input("House? ")
        return cls(name, house)

# end class

def main():
    student = Student.get()
    print(student)



if __name__ == "__main__":
    main()

