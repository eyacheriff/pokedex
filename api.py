import requests


def chercher(nom):
    url = "https://pokeapi.co/api/v2/pokemon/" + nom
    try:
        reponse = requests.get(url, timeout=10)
    except:
        print("pas de reseau")
        return None
    if reponse.status_code != 200:
        print("introuvable")
        return None
    data = reponse.json()
    return{"nom": data["name"], "taille": data["height"], "poids": data["weight"]}
