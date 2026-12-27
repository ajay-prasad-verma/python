class Cat:
    MEOWS = 3

    def meow(self):

        print("Self:", self.MEOWS)  #can be changed by class instance like i did cat.MEOWS = 10
        print("Class:", Cat.MEOWS)

        for _ in range(cat.Cat):
            print("Meow")


cat = Cat()

cat.MEOWS = 10
cat.meow()