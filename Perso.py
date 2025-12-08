def creerPerso():
    name = str(input("Quel est le nom du personnage ? "))
    types = ["1: Mage", "2: Guerrier", "3: Ogre", "4: Sorcière"]
    for i in types:
        print(i)
    choix = int(input("Quelle est sa classe ? "))
    type = types[choix-1]
    level = int(input("Quel est le niveau de " + name + "? (base : 1) ")) or 1
    lifepoints = int(input("Combien de points de vie à le personnage ? (Base : 100) ")) or 100
    strength = int(input("Quelle est sa force ? "))
    perso = Personnage(name, type, level, lifepoints, strength)
    return perso

class Personnage:
    def __init__(self, name, type, level, lifepoints, strength):
        self.name = name
        self.type = type
        self.level = level
        self.lifepoints = lifepoints
        self.strength = strength
    
    def printPerso(self):
        for i in range(100):
            print(" ")
        print("Son nom est:", self.name)
        print(" ")
        print("Sa classe est:", self.type)
        print(" ")
        print("Son niveau est:", self.level)
        print(" ")
        print(self.name, "a", self.lifepoints, "points de vie")
        print(" ")
        print(self.name, "a", self.strength, "points de force")
    
creerPerso().printPerso()