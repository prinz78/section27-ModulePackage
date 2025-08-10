#Creation d'un module bblog a importer dans le main

class Article:
    def __init__(self,numero, nom, model):
        self.numero = numero
        self.nom = nom
        self.model = model

    def affichage_article(self):
        print(f"article : {self.numero}, {self.nom}, {self.model}")


