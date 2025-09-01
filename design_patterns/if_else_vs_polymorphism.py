from abc import ABC, abstractmethod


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

# abstract class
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