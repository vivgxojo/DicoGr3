import pytest
from dico2 import *

def test_gagnant():
    #arrange
    dict_joueur1 = {
        "attaque": 5,
        "PV": 56
    }
    dict_joueur2 = {
        "attaque": 7,
        "PV": 52
    }
    resultat_attendu = "joueur 1"
    #act
    resultat = gagnant(dict_joueur1, dict_joueur2)
    #assert
    assert resultat == resultat_attendu
#TODO : écrire 2 autres tests pour couvrir tous les choix de la fonctions

def test_attaque():
    #arrange
    dict_joueur1 = {
        "attaque": 5,
        "PV": 56
    }
    dict_joueur2 = {
        "attaque": 7,
        "PV": 52
    }
    #act
    j1, j2 = attaque(dict_joueur1, dict_joueur2)
    #assert
    assert j1['PV'] == 49
    assert j2['PV'] == 47

#TODO : Corriger le test pour prendre en compte la défense
#TODO : Ajouter d'autres tests
#TODO Défi : Faire un test avec un plan de tests en utilisant @pytest.mark.parametrize