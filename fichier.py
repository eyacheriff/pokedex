import json
pokedex="pokedex.json"
def charger(pokedex):
    with open(pokedex, "r",encoding="utf-8") as f:
        fichier= json.load(f)
    return fichier
def sauvegarder(pokedex,fichier):
    with open(pokedex,"w",encoding="utf-8")as f:
        json.dump(fichier,f,indent=4)

