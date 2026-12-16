# ==================== PARTIE 1 : saisie d'un étudiant ====================

matricule_existant = "ETU001"

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
filiere = input("Filière : ")

valide = True

if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans")
    valide = False
elif matricule == matricule_existant:
    print("Erreur : ce matricule existe déjà")
    valide = False
else:
    print("Étudiant enregistré avec succès")
    print("----- Résumé -----")
    print("Matricule :", matricule)
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Âge :", age)
    print("Filière :", filiere)


# ==================== PARTIE 2 : menu ====================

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


# ==================== PARTIE 3 : dictionnaire ====================

if valide:
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    print("Dictionnaire créé :", etudiant)


# ==================== PARTIE 4 : tuple des filières ====================

filieres = ("GELO", "SRT", "DevWeb")

print("Filières disponibles :")
for f in filieres:
    print("-", f)
print("Nombre de filières :", len(filieres))

if valide:
    if filiere in filieres:
        print("La filière", filiere, "existe")
    else:
        print("Erreur : cette filière n'existe pas")
        valide = False


# ==================== PARTIE 5 : liste des étudiants ====================

etudiants = []

# a) Ajouter plusieurs étudiants
etudiants.append({"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"})
etudiants.extend([
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"},
    {"matricule": "ETU004", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"}
])

# Ajouter l'étudiant saisi en Partie 1 (si tout est valide)
if valide:
    existe = False
    for e in etudiants:
        if e["matricule"] == matricule:
            existe = True
    if existe:
        print("Erreur : ce matricule existe déjà dans la liste")
    else:
        etudiants.append(etudiant)
        print("Étudiant ajouté à la liste")

# b) Afficher la liste complète
print("\n--- Liste des étudiants ---")
for e in etudiants:
    print(e["matricule"], e["nom"], e["prenom"], e["age"], e["filiere"])

# c) Nombre total d'étudiants
print("Nombre total d'étudiants :", len(etudiants))

# d) Rechercher un étudiant par matricule
recherche = input("Matricule à rechercher : ")
trouve = False
for e in etudiants:
    if e["matricule"] == recherche:
        print("Étudiant trouvé :", e["nom"], e["prenom"], e["filiere"])
        trouve = True
if trouve == False:
    print("Aucun étudiant avec ce matricule")

# e) Afficher un étudiant à partir de son indice
indice = int(input("Indice dans la liste : "))
if indice >= 0 and indice < len(etudiants):
    print(etudiants[indice])
else:
    print("Indice invalide")

# f) Vérifier si un étudiant appartient à la liste
inconnu = {"matricule": "ETU099", "nom": "BA", "prenom": "Awa", "age": 21, "filiere": "SRT"}
if inconnu in etudiants:
    print("Cet étudiant est dans la liste")
else:
    print("Cet étudiant n'est pas dans la liste")

# g) Trier les étudiants selon un critère (nom ou age)
critere = input("Trier par (nom ou age) : ")
if critere == "nom" or critere == "age":
    for i in range(len(etudiants)):
        for j in range(i + 1, len(etudiants)):
            if etudiants[i][critere] > etudiants[j][critere]:
                temp = etudiants[i]
                etudiants[i] = etudiants[j]
                etudiants[j] = temp
    print("--- Liste triée ---")
    for e in etudiants:
        print(e["matricule"], e["nom"], e["prenom"], e["age"])
else:
    print("Critère invalide")
    # ==================== PARTIE 6 : notes et moyennes ====================

# On choisit l'étudiant à qui on ajoute les notes
matricule_notes = input("Matricule de l'étudiant (saisie des notes) : ")

trouve_notes = False
for e in etudiants:
    if e["matricule"] == matricule_notes:
        trouve_notes = True
        etudiant_notes = e

if trouve_notes == False:
    print("Aucun étudiant avec ce matricule")
else:
    # a) Demander les trois notes
    # b) Vérifier que chaque note est comprise entre 0 et 20
    note_python = float(input("Note de Python : "))
    while note_python < 0 or note_python > 20:
        print("Erreur : la note doit être comprise entre 0 et 20")
        note_python = float(input("Note de Python : "))

    note_maths = float(input("Note de Mathématiques : "))
    while note_maths < 0 or note_maths > 20:
        print("Erreur : la note doit être comprise entre 0 et 20")
        note_maths = float(input("Note de Mathématiques : "))

    note_anglais = float(input("Note d'Anglais : "))
    while note_anglais < 0 or note_anglais > 20:
        print("Erreur : la note doit être comprise entre 0 et 20")
        note_anglais = float(input("Note d'Anglais : "))

    # c) Stocker les notes dans un dictionnaire
    notes = {
        "Python": note_python,
        "Mathématiques": note_maths,
        "Anglais": note_anglais
    }
    etudiant_notes["notes"] = notes

    # d) Calculer la moyenne
    moyenne = (note_python + note_maths + note_anglais) / 3
    etudiant_notes["moyenne"] = moyenne
    print("Notes enregistrées. Moyenne :", round(moyenne, 2))
    # ==================== PARTIE 7 : bulletin de notes ====================

matricule_bulletin = input("Matricule de l'étudiant (bulletin) : ")

trouve_bulletin = False
for e in etudiants:
    if e["matricule"] == matricule_bulletin:
        trouve_bulletin = True
        if "notes" in e:
            print("==================================")
            print("         BULLETIN DE NOTES")
            print("==================================")
            print("Matricule :", e["matricule"])
            print("Nom :", e["nom"])
            print("Prénom :", e["prenom"])
            print()
            print("Matières".ljust(20), "Notes")
            print("----------------------------------")
            for matiere in e["notes"]:
                print(matiere.ljust(20), e["notes"][matiere])
            print("----------------------------------")
            print("Moyenne générale".ljust(20), round(e["moyenne"], 2))
            if e["moyenne"] >= 10:
                print("Décision : ADMIS")
            else:
                print("Décision : AJOURNÉ")
            print("==================================")
        else:
            print("Les notes de cet étudiant ne sont pas encore enregistrées")

if trouve_bulletin == False:
     print("Aucun étudiant avec ce matricule")