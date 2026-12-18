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
        print("Moyenne de la classe :", somme / evalues)
        print("Meilleure moyenne :", meilleure)
        print("Plus faible moyenne :", plus_faible)
        print("Étudiants ayant une moyenne >= 15 :")
        for e in etudiants:
            if "moyenne" in e and e["moyenne"] >= 15:
                print("-", e["prenom"], e["nom"], ":", e["moyenne"])
    else:
        print("Aucun étudiant évalué")
    print("==================================")