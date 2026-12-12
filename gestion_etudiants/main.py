# Partie 1 : saisie d'un étudiant

matricule_existant = "ETU001"

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
filiere = input("Filière : ")

if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans")
elif matricule == matricule_existant:
    print("Erreur : ce matricule existe déjà")
else:
    print("Étudiant enregistré avec succès")
    print("----- Résumé -----")
    print("Matricule :", matricule)
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Âge :", age)
    print("Filière :", filiere)