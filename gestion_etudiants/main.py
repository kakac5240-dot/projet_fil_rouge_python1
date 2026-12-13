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
    # Partie 2 : menu

choix = ""

while choix != "7":
    print("========================================")
    print("        GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")
    choix = input("Votre choix : ")

    if choix == "1":
        print("Ajouter un étudiant")
    elif choix == "2":
        print("Afficher les étudiants")
    elif choix == "3":
        print("Rechercher un étudiant")
    elif choix == "4":
        print("Enregistrer les notes")
    elif choix == "5":
        print("Afficher le bulletin")
    elif choix == "6":
        print("Afficher les statistiques")
    elif choix == "7":
        print("Au revoir")
    else:
            print("Choix invalide")

            
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    print("Étudiant enregistré avec succès")
    print("----- Résumé -----")
    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom :", etudiant["prenom"])
    print("Âge :", etudiant["age"])
    print("Filière :", etudiant["filiere"])