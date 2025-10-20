dict_notes = {
    'Émile' : 50,
    'Bob' : 70,
    'Joe' : 80,
    'Charlie' : 90,
    'Alex' : 100
}
print(dict_notes)

dict_notes['Julia'] = 99    # Ajoutr un item
dict_notes['Émile'] = 56    # Modifier un item
del dict_notes['Bob']       # Supprimer un item

for key, value in dict_notes.items(): #.items() : lignes du dictionnaire
    print(f"{key:<15} {value}%")

nom = 'Bob'
if nom in dict_notes:
    print(dict_notes[nom])
else:
    print(nom, "n'est pas dans la classe")

noms = list(dict_notes.keys()) # liste des clés
print(noms)
notes = list(dict_notes.values()) #liste des valeurs
print(notes)

#moyenne
print("Moyenne:", sum(notes)/len(notes))
#nb d'étudiants
print("Nombre d'édutiants:", len(dict_notes))
#nb de succès
nb_succes = 0
for i in range(len(dict_notes)):
    if list(dict_notes.values())[i] >= 60:
        nb_succes += 1
print("Nombre de succès:", nb_succes)

#nb d'échecs
nb_fail = 0
for nom, note in dict_notes.items():
    if note < 60:
        nb_fail += 1
print("Nombre d'échecs:", nb_fail)