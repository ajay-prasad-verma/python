class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Name Missing.")
        self.name = name



class Student(Wizard):

    def __init__(self, name, house):
        super().__init__(name)  # super().__init__(name, age)7
        self.house = house


class Professor(Wizard):

    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject


wizard = Wizard("Rolen")
student = Student("Harry", "Gryffindor")
professor = Professor("Ron", "Happy Hylowen")