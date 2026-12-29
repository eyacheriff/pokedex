from fichier import charger, sauvegarder
from api import chercher
pokedex ="pokedex.json"
def afficher(podex):
    for p in podex:
        print(f"{p['nom']}, {p['taille']}, {p['poids']}")


def ajouter(podex, nom, taille, poids):
    podex.append({"nom": nom, "taille": taille, "poids": poids})
def rechercher(podex, nom):
    for p in podex:
        if p["nom"] == nom:
            print(p['nom'], p['taille'], p['poids'])
            return
    p = chercher(nom)
    if p:
        print(p['nom'], p['taille'], p['poids'])
def donner_nom():
    nom = input("nom : ")
    if not nom:
        print("saisie invalide")
    return nom 
def menu():
    podex =charger(pokedex)
    while True:
        print("1.afficher -2.ajouter -3.rechercher -4.quiter")
        choix = input("choix :")
        if choix == "1":
            afficher(podex)
        elif choix == "2":
            nom = donner_nom()
            if nom:
                p =chercher(nom)
                if p:
                    ajouter(podex, p['nom'], p['taille'], p['poids'])
                    sauvegarder(pokedex, podex)
                    print("ajout avec succe")
                else:
<<<<<<< Updated upstream
                    print("introuvable")
=======
                    print("pokemon introuvable")
>>>>>>> Stashed changes
        elif choix == "3":
            nom = donner_nom()
            if nom:
                rechercher(podex, nom)
        elif choix == "4":
            print("au revoir")
            break
        else:
            print("choix invalide")
menu()
