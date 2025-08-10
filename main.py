# LEs modules sont des fonctionalités ecrit en python a telecharger pour faciliter le travail de codage
# Les packages sont un enssembles de modules specialisé dans une ou plusieurs fonctionalités
# Les Package non crée par moi meme peuvent s'installer avec la commande pip install à partire du site pip

# il faut d'abord importer le module :
# import module

import os

import matplotlib.pyplot as plt

import bblog

# importer le module telechargé Emoji  en creant un aliace avec le mot clé as
import emoji as emj

# importer le module telechargé requests  sans aliace, ce module sert a utiliser le protocole HTTPS
import requests

# Importer matloblib avec une syntaxe plus simple a lire et plus courte
import matplotlib.pyplot as ptl

# j'importe le package travel

from travel.avion import Avion

# utilser les fonctions des modules :
# module.fonction_1(...)
# module.fonction_2(...)


# Modules os permet d'interagire avec le systeme d'exploitation
    # Repertoires courant et listes des fichiers Repertoires avec la fonction getcwd() + lister le contenus du repertoir courant:
print(os.getcwd())
print(os.listdir())

    # Chqnger ou se deplacer parmis les repertoires pour les exploiter:
os.chdir('..')
print(os.listdir())
os.chdir('section27 modules&packages/')
print(os.getcwd())

    # Crée un dossier
#os.mkdir('test1')
os.chdir('test1/')
print(os.getcwd())
#os.mkdir('test2')
print(os.listdir())

    # Construire un chemin absolue pour pouvoir utiliser le vraie chemin du fichier qu'on veut exploiter
os.chdir('../test1/test2/')
print(os.getcwd())
path = os.path.join(os.getcwd(), 'fichier1.txt')
print(path)

    # effacer un fichier
#os.remove('fichier1.txt')

    # effacer un repertoire
#os.removedirs('test2')

    # il est possible d'interagire avec les perepheriques comme l'exemple
print(os.cpu_count())

# Importation du module bblog crée par moi meme pour l'apliquer sur le main

b_article = bblog.Article(44,'sony','Bavaria')

b_article.affichage_article()

# Importation du Package travel crée par moi meme pour l'apliquer sur le main

boeng_77 = Avion(77,"boeng", "starship")

boeng_77.affichage_avion()

# Importation du Package emoji telechargé sur pypi.org pour l'apliquer sur le main

print(emj.emojize("j'aime pyton :red_heart:", variant="emoji_type"))

# Module requests qui permet de faire des requetes HTTP
    # aller sur une adresse web et capturer la reponse du serveur. 200 signifie que le serveur du site a etait atteint
response = requests.get("http://www.example.com")

    # afficher l'objet response
print(response)

     #afficher l'etat de la connection avec le serveur serveur 200 ou 404
print(response.status_code)
    #afficher le contenu du serveur dans notre cas le contenu de la page qeb
print(response.content)

    # je fait un exemple d'une api qu'on recupere pour afficher les noms des personnes qui sont sur la station international ISS

response2 = requests.get("http://api.open-notify.org/astros.json")

if response2.status_code == 200:

    print(type(response2.content))

    # quand la reponse est de type <bytes> il faut convertire le reponse en format json
    response_json = response2.json()
    print(response_json)

    message = response_json['message']
    vaisseau = response_json['number']
    nom = response_json['people']

    print(message)
    print(vaisseau)
    print(nom)


else :
    print("l'api ne fonctionne pas")

# Module matplotlib qui permet de dessiner des graphe mqthemqtiaue
    #creation d'un graphe en noman des abscice et corrdonees avec le titre du graph
plt.title('gestion des ventes')
plt.xlabel("temps (jours)")
plt.ylabel('prix ($)')

# creation de deux courbes avec les abiscices et les ordonnes corespendant
plt.plot([5,6,7,8],[5,14,3,8])
plt.plot([6,7,8,9],[2,5,12,9])

# Creation d'une courbe avec des points en forme de x
plt.plot([4,5,6,7],[7,9,2,11], 'x')

# afficher le graphe
plt.show()



# Module turtle qui permet de crée des images en forme graphique

