"""
.super() method example

Usages:
- call to init super class.
- to call parent definitions from child class.

"""

class DartVader:
    def __init__(self, type, force_side):
        self.type = type
        self.force_side = force_side

    def speak(self):
        print(f"I'm from {self.force_side}")

    def mood(self):
        print("evil")

class LukeSkywalker(DartVader):
    def __init__(self, master):
        self.master = master
        #call to init super class.
        super().__init__(type="Jedi", force_side="Light Side")

    def mood(self):
        print("good")

    def parent_mood(self):
        #to call parent definitions from child class.
        super().mood()


luke = LukeSkywalker(master="Yoda")
luke.speak()
luke.mood()
luke.parent_mood()  # call to parent method