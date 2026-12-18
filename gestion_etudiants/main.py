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
    # ==================== PARTIE 8 : statistiques de la classe ====================

evalues = 0
admis = 0
ajournes = 0
somme = 0
meilleure = 0
plus_faible = 20

for e in etudiants:
    if "moyenne" in e:
        evalues = evalues + 1
        somme = somme + e["moyenne"]
        if e["moyenne"] >= 10:
            admis = admis + 1
        else:
            ajournes = ajournes + 1
        if e["moyenne"] > meilleure:
            meilleure = e["moyenne"]
        if e["moyenne"] < plus_faible:
            plus_faible = e["moyenne"]

print("==================================")
print("     STATISTIQUES DE LA CLASSE")
print("==================================")
print("Nombre d'étudiants :", len(etudiants))
print("Étudiants évalués :", evalues)
print("Étudiants admis :", admis)
print("Étudiants ajournés :", ajournes)
if evalues > 0:
    print("Moyenne de la classe :", round(somme / evalues, 2))
    print("Meilleure moyenne :", round(meilleure, 2))
    print("Plus faible moyenne :", round(plus_faible, 2))
    print("Étudiants ayant une moyenne >= 15 :")
    for e in etudiants:
        if "moyenne" in e and e["moyenne"] >= 15:
            print("-", e["prenom"], e["nom"], ":", round(e["moyenne"], 2))
else:
    print("Aucun étudiant évalué")
print("==================================")
# ==================== PARTIE 9 : fonctions ====================

filieres = ("GELO", "SRT", "DevWeb")

etudiants = [
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"},
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"},
    {"matricule": "ETU004", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"}
]


def afficher_menu():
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


def calculer_moyenne(notes):
    return (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3


def saisir_notes(etudiant):
    notes = {}
    for matiere in ["Python", "Mathématiques", "Anglais"]:
        note = float(input("Note de " + matiere + " : "))
        while note < 0 or note > 20:
            print("Erreur : la note doit être comprise entre 0 et 20")
            note = float(input("Note de " + matiere + " : "))
        notes[matiere] = note
    etudiant["notes"] = notes
    etudiant["moyenne"] = calculer_moyenne(notes)
    print("Notes enregistrées. Moyenne :", round(etudiant["moyenne"], 2))


def generer_bulletin(etudiant):
    if "notes" not in etudiant:
        print("Les notes de cet étudiant ne sont pas encore enregistrées")
    else:
        print("==================================")
        print("         BULLETIN DE NOTES")
        print("==================================")
        print("Matricule :", etudiant["matricule"])
        print("Nom :", etudiant["nom"])
        print("Prénom :", etudiant["prenom"])
        print("Matières \t Notes")
        print("----------------------------------")
        for matiere in etudiant["notes"]:
            print(matiere, "\t", etudiant["notes"][matiere])
        print("----------------------------------")
        print("Moyenne générale \t", round(etudiant["moyenne"], 2))
        if etudiant["moyenne"] >= 10:
            print("Décision : ADMIS")
        else:
            print("Décision : AJOURNÉ")
        print("==================================")


def statistiques_classe(etudiants):
    evalues = 0
    admis = 0
    ajournes = 0
    somme = 0
    meilleure = 0
    plus_faible = 20

    for e in etudiants:
        if "moyenne" in e:
            evalues = evalues + 1
            somme = somme + e["moyenne"]
            if e["moyenne"] >= 10:
                admis = admis + 1
            else:
                ajournes = ajournes + 1
            if e["moyenne"] > meilleure:
                meilleure = e["moyenne"]
            if e["moyenne"] < plus_faible:
                plus_faible = e["moyenne"]

    print("==================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", evalues)
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)
    if evalues > 0:
        print("Moyenne de la classe :", round(somme / evalues, 2))
        print("Meilleure moyenne :", round(meilleure, 2))
        print("Plus faible moyenne :", round(plus_faible, 2))
        print("Étudiants ayant une moyenne >= 15 :")
        for e in etudiants:
            if "moyenne" in e and e["moyenne"] >= 15:
                print("-", e["prenom"], e["nom"], ":", round(e["moyenne"], 2))
    else:
        print("Aucun étudiant évalué")
    print("==================================")
moyenne_lambda = lambda n1, n2, n3: (n1 + n2 + n3) / 3

print("Test lambda :", round(moyenne_lambda(15, 12, 16), 2))   # doit afficher 14.33

# ---------- Programme principal ----------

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