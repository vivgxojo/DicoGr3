def attaque(j1: dict, j2: dict) -> tuple[dict, dict]:
    """
    Simuler une attaque entre les 2 joueurs
    :param j1: dictionnaire des stats du joueur 1
    :param j2: dictionnaire des stats du joueur 2
    :return: les dictionnaires mis-à-jour arpès l'attaque
    """
    # pv j2 = pv j2 - attaque j1
    # pv j1 = pv j1 - attaque j2
    j2["PV"] = j2["PV"] - j1["attaque"]
    j1["PV"] = j1["PV"] - j2["attaque"]
    return j1, j2

def gagnant(joueur1, joueur2) -> str:
    """
    Déterminer le gagnant
    :param joueur1: dictionnaire des stats du joueur 1
    :param joueur2: dictionnaire des stats du joueur 2
    :return: le nom du gagnant ("joueur 1" ou "joueur 2")
    """
    # si pv j1 > pv j2 : j1 gagne
    # sinon j2 gagne
    if joueur1["PV"] > joueur2["PV"]:
        return "joueur 1"
    elif joueur1["PV"] < joueur2["PV"]:
        return "joueur 2"
    else:
        return "match null"

dict_joueur1 = {
    "attaque" : 5,
    "PV" : 100
}
dict_joueur2 = {
    "attaque" : 7,
    "PV" : 100
}

# programme principal
# TODO : faire une boucle pour avoir plusieurs attaque
# TODO : générer des valeurs aléatoires pour les attaques
# TODO : ajouter la défense
print(dict_joueur1, dict_joueur2)
dict_joueur1, dict_joueur2 = attaque(dict_joueur1, dict_joueur2)
print(dict_joueur1, dict_joueur2)
print("Gagnant:", gagnant(dict_joueur1, dict_joueur2))