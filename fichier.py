import json
podex="podex.json"
def charger(podex):
    with open(podex, "r",encoding="utf-8") as f:
        fichier= json.load(f)
    return fichieru
def sauvgarder(podex,fichier):
    with open(podex,"w",encoding="utf-8")as f:
        json.dump(fichier,f,indent=4)

