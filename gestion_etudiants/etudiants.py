def ajouter_etudiant(etudiants, filieres):
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    existe = False
    for e in etudiants:
        if e["matricule"] == matricule:
            existe = True

    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans")
    elif existe:
        print("Erreur : ce matricule existe déjà")
    elif filiere not in filieres:
        print("Erreur : cette filière n'existe pas")
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        etudiants.append(etudiant)
        print("Étudiant enregistré avec succès")


def afficher_etudiants(etudiants):
    print("--- Liste des étudiants ---")
    for e in etudiants:
        print(e["matricule"], e["nom"], e["prenom"], e["age"], e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))


def rechercher_etudiant(etudiants, matricule):
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None