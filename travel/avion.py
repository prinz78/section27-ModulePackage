#Creation d'un module fesant partie du package travel a importer dans le main

class Avion:
    def __init__(self,numero, nom, model):
        self.numero = numero
        self.nom = nom
        self.model = model

    def affichage_avion(self):
        print(f"Avion : {self.numero}, {self.nom}, {self.model}")


