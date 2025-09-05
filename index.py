# Lire la phrase qui se termine par un point
phrase = input("Entrez une phrase qui se termine par un point : ")

# Initialiser les compteurs
longueur = 0
nb_mots = 0
nb_voyelles = 0

voyelles = "aeiouyAEIOUY"
dans_mot = False

for c in phrase:
    longueur += 1
    if c in voyelles:
        nb_voyelles += 1
    if c != ' ' and c != '.':
        if not dans_mot:
            nb_mots += 1
            dans_mot = True
    elif c == ' ':
        dans_mot = False

print("Longueur de la phrase :", longueur)
print("Nombre de mots :", nb_mots)
print("Nombre de voyelles :", nb_voyelles)