import os
import json
import random

FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "joueurs.json")

COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nAppuie sur Entrée pour continuer...")

def confirmer_quitter():
    """Renvoie True si le joueur veut quitter, False sinon."""
    while True:
        reponse = input("Êtes-vous sûr de vouloir quitter ? (oui/non) : ").strip().lower()
        if reponse == "oui":
            return True
        elif reponse == "non":
            return False
        else:
            print("Réponse invalide, tape oui ou non.")

def charger():
    if not os.path.exists(FICHIER):
        return {}
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            donnees = json.load(f)
    except json.JSONDecodeError:
        return {}
    if not isinstance(donnees, dict):   
        return {}
    return donnees

def sauvegarder(joueurs):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(joueurs, f, indent=4, ensure_ascii=False)

def ajouter_joueur(joueurs, pseudo):
    """Ajoute un nouveau joueur dans le dictionnaire ET dans le fichier json."""
    joueurs[pseudo] = {"victoires": 0, "serie": 0, "meilleure_serie": 0}
    sauvegarder(joueurs)
    print(f"{pseudo} a été ajouté dans {FICHIER}")

def menu_connexion(joueurs):
    while True:
        clear()
        print("=== MORPION ===")
        print("1. Se connecter")
        print("2. Créer un compte")
        print("3. Quitter")
        choix = input("\nTon choix : ")

        if choix == "1":
            pseudo = input("Pseudo : ").strip()
            if pseudo in joueurs:
                return pseudo
            print("Ce pseudo n'existe pas.")
            pause()
        elif choix == "2":
            pseudo = input("Choisis un pseudo : ").strip()
            if pseudo == "":
                print("Le pseudo ne peut pas être vide.")
            elif pseudo in joueurs:
                print("Ce pseudo existe déjà.")
            else:
                ajouter_joueur(joueurs, pseudo)
                pause()
                return pseudo
            pause()
        elif choix == "3":
            if confirmer_quitter():
                return None
        else:
            print("Choix invalide")
            pause()

def afficher_grille(g):
    print("--- Grille de JEU ---")
    print(" | ".join(g[0:3]))
    print(" | ".join(g[3:6]))
    print(" | ".join(g[6:9]))

def gagnant(g):
    for a, b, c in COMBOS:
        if g[a] != "_" and g[a] == g[b] == g[c]:
            return g[a]
    return None

def partie():
    """Renvoie 'victoire', 'defaite' ou 'nul'."""
    g = ["_"] * 9  
    tour_joueur = True

    while True:
        clear()
        afficher_grille(g)

        if tour_joueur:
            case = input("\nTa case (1 à 9, de gauche à droite puis de haut en bas) : ")
            if not case.isdigit() or not 1 <= int(case) <= 9:
                print("Entre un nombre entre 1 et 9.")
                pause()
                continue
            case = int(case) - 1
            if g[case] != "_":
                print("Case déjà prise !")
                pause()
                continue
            g[case] = "X"
        else:
            libres = [i for i in range(9) if g[i] == "_"]
            g[random.choice(libres)] = "O"

        vainqueur = gagnant(g)
        if vainqueur == "X":
            clear()
            afficher_grille(g)
            print("\nBravo, tu as gagné !")
            return "victoire"
        if vainqueur == "O":
            clear()
            afficher_grille(g)
            print("\nPerdu...")
            return "defaite"
        if "_" not in g:
            clear()
            afficher_grille(g)
            print("\nMatch nul !")
            return "nul"

        tour_joueur = not tour_joueur

def jouer(joueurs, pseudo):
    while True:
        resultat = partie()
        j = joueurs[pseudo]

        if resultat == "victoire":
            j["victoires"] += 1
            j["serie"] += 1
            if j["serie"] > j["meilleure_serie"]:
                j["meilleure_serie"] = j["serie"]
        elif resultat == "defaite":
            j["serie"] = 0

        sauvegarder(joueurs)
        print("Victoires d'affilée en cours :", j["serie"])

        if input("\nRejouer ? (o/n) : ").lower() != "o":
            break

def afficher_scores(joueurs, pseudo):
    clear()
    print("=== TABLEAU DES SCORES ===")
    print("\n--- TOP 3 (victoires d'affilée) ---")

    classement = sorted(joueurs.items(), key=lambda x: x[1]["meilleure_serie"], reverse=True)
    for i, (nom, stats) in enumerate(classement[:3]):
        print(f"{i + 1}. {nom} : {stats['meilleure_serie']}")

    j = joueurs[pseudo]
    print(f"\nTes victoires d'affilée en cours : {j['serie']}")
    print(f"Ton record : {j['meilleure_serie']}")
    pause()

def main():
    joueurs = charger()
    pseudo = menu_connexion(joueurs)
    if pseudo is None:
        return

    while True:
        clear()
        print(f"=== MENU === (connecté : {pseudo})")
        print("1. Jouer")
        print("2. Voir les scores")
        print("3. Quitter")
        choix = input("\nTon choix : ")

        if choix == "1":
            jouer(joueurs, pseudo)
        elif choix == "2":
            afficher_scores(joueurs, pseudo)
        elif choix == "3":
            if confirmer_quitter():
                break
        else:
            print("Choix invalide")
            pause()


main()