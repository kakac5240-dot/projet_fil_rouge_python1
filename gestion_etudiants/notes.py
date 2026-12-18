moyenne_lambda = lambda n1, n2, n3: (n1 + n2 + n3) / 3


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
    print("Notes enregistrées. Moyenne :", etudiant["moyenne"])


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
        print("Moyenne générale \t", etudiant["moyenne"])
        if etudiant["moyenne"] >= 10:
            print("Décision : ADMIS")
        else:
            print("Décision : AJOURNÉ")
        print("==================================")