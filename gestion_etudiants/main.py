from menu import afficher_menu
from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant
from notes import moyenne_lambda, saisir_notes, generer_bulletin
from statistiques import statistiques_classe

filieres = ("GELO", "SRT", "DevWeb")

etudiants = [
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"},
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"},
    {"matricule": "ETU004", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"}
]

print("Test lambda :", moyenne_lambda(15, 12, 16))   # doit afficher 14.333333333333334

choix = ""
while choix != "7":
    afficher_menu()
    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant(etudiants, filieres)
    elif choix == "2":
        afficher_etudiants(etudiants)
    elif choix == "3":
        e = rechercher_etudiant(etudiants, input("Matricule : "))
        if e == None:
            print("Aucun étudiant avec ce matricule")
        else:
            print("Étudiant trouvé :", e["nom"], e["prenom"], e["filiere"])
    elif choix == "4":
        e = rechercher_etudiant(etudiants, input("Matricule : "))
        if e == None:
            print("Aucun étudiant avec ce matricule")
        else:
            saisir_notes(e)
    elif choix == "5":
        e = rechercher_etudiant(etudiants, input("Matricule : "))
        if e == None:
            print("Aucun étudiant avec ce matricule")
        else:
            generer_bulletin(e)
    elif choix == "6":
        statistiques_classe(etudiants)
    elif choix == "7":
        print("Au revoir")
    else:
        print("Choix invalide")