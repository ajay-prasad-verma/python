
import random

class Hat:
    
    houses = ["Noida", "Delhi", "Gurgaon"]   # class variable  now it is not accessable by self.house

    @classmethod
    def sort(cls, name):   # we can call this method whithout intianciating Student class
        print(name, "is in", random.choice(cls.houses) )


Hat.sort("Harry")    #same like static method accessable by classname