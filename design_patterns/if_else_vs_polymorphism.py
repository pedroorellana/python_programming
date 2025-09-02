"""
Abstract class & polymorphism permit to extend the functionality for new cases without having
 to modify the existing code or maintain a complex if else logic.

 in line with S.O.L.I.D principles.

 - Open/Closed Principle: The code is open for extension but closed for modification. New character classes can be added without changing the existing code.

"""


from abc import ABC, abstractmethod

# Else if approach
def print_character_info(character: str):
    if character == "tulio trivino":
        print("Soy el mejor")
    elif character == "juan carlos bodoque":
        print("Nunca habia visto tanta caca junta")
    elif character == "juanin":
        print("Estamos al aire tulio!")
    else:
        print("Character not found")
    

print_character_info("tulio trivino")

##########################
# abstract class Approach
class character(ABC):
    @abstractmethod
    def print_info(self):
        pass


class tulio_trivino(character):
    def print_info(self):
        print("Soy el mejor")

class juan_carlos_bodoque(character):
    def print_info(self):
        print("Nunca habia visto tanta caca junta")

class juanin(character):
    def print_info(self):
        print("Estamos al aire tulio!")


juan_carlos_bodoque().print_info()