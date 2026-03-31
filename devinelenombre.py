import random

def devine_le_nombre():
    """
    Jeu où le joueur doit deviner un nombre aléatoire
    dans un nombre limité de tentatives.
    """
    # Génère un nombre aléatoire entre 1 et 100
    nombre_secret = random.randint(1, 100)
    tentatives_max = 10  # Limite du nombre d'essais

    print("Bienvenue dans le jeu 'Devine le nombre' !")
    print("J'ai choisi un nombre entre 1 et 100.")
    print(f"Vous avez {tentatives_max} tentatives pour le trouver.\n")

    for tentative in range(1, tentatives_max + 1):
        try:
            choix = int(input(f"Tentative {tentative} : Entrez votre nombre : "))
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre entier.\n")
            continue  # Ne compte pas cette tentative

        # Vérifie si le nombre est dans la plage autorisée
        if choix < 1 or choix > 100:
            print("Veuillez entrer un nombre entre 1 et 100.\n")
            continue

        # Compare la proposition avec le nombre secret
        if choix == nombre_secret:
            print(f"Bravo ! Vous avez trouvé le nombre en {tentative} tentatives.")
            break
        elif choix < nombre_secret:
            print("Trop petit ! Essayez encore.\n")
        else:
            print("Trop grand ! Essayez encore.\n")
    else:
        # S'exécute si la boucle se termine sans break
        print(f"Dommage, vous avez utilisé toutes vos tentatives. Le nombre était {nombre_secret}.")

# Lancer le jeu
if __name__ == "__main__":
    devine_le_nombre()
