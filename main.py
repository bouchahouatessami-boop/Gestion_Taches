#  saisir le nombre des taches
def saisir_N():
    n = int(input("donner le nombre des tâches"))
    while not(n > 0):
        n = int(input("redonner le nombre des tâches"))
    return n

#  saisir la liste des taches
def saisir_les_taches(n):
    ch = ""
    for i in range(n):
        ch += f"la NOTE N°{i} est : " + input(f"donner la tâche N°{i} ") + "\n"
    return ch
# ajouter une tache 
def ajouter_tache(ch):
    titre = input("Titre de la tâche : ")
    num= len(ch.split("\n")) - 1
    ch += f"la NOTE N°{num} est : {titre}\n"
    print("Tâche ajoutée avec succès.")
    return ch

# afficher une tache 
def afficher(ch):
    print("\n--- LISTE DES TACHES ---")
    print(ch)

# rechercher une tache 
def rechercher(ch):
    note = int(input("donner le N ° de la note "))
    list = ch.split("\n")
    if 0 <= note < len(list) and list[note - 1] != "":
        print(f"la Note N ° {note} existe")
    else:
        print(f"la Note N ° {note} n'existe pas")
# modifier une tache
def modifier_tache(ch):
    num = input("donner le N° de la tâche à modifier : ")
    lignes = ch.split("\n")
    if num.isdigit() and int(num) < len(lignes) - 1:
        num = int(num)
        titre = input("Nouveau titre : ")
        nouvelle = f"la NOTE N°{num} est : {titre}"
        if TERMINEE in lignes[num]:      # on garde l'état de la tâche
            nouvelle += TERMINEE
        lignes[num] = nouvelle
        ch = "\n".join(lignes)
        print("Tâche modifiée avec succès.")
    else:
        print("Cette tâche n'existe pas.")
    return ch

# supprimer une tache (avec confirmation)
def supprimer_tache(ch):
    num = input("donner le N° de la tâche à supprimer : ")
    lignes = ch.split("\n")[:-1]
    if num.isdigit() and int(num) < len(lignes):
        num = int(num)
        confirm = input(f"Supprimer la tâche N°{num} ? (o/n) : ").lower()
        if confirm == "o":
            ch = ""
            j = 0
            for i in range(len(lignes)):
                if i != num:
                    ch += f"la NOTE N°{j} est : " + lignes[i].split(" est : ", 1)[1] + "\n"
                    j += 1
            print("Tâche supprimée avec succès.")
        else:
            print("Suppression annulée.")
    else:
        print("Cette tâche n'existe pas.")
    return ch
# GESTION DES TACHES ET DES COMMANDES
def service(ch):
    while True :
        print("\n=== GESTION DES TACHES ===")
        print("0. Quitter")
        print("1. Ajouter une tache")
        print("2. Afficher ")
        print("3. Rechercher")
        print("4. Modifier une tache")
        print("5. Supprimer une tache")

        choix= int(input("taper votre choix."))
   
        
        if choix== 0:
            print ("au revoir")
        elif choix == 1:
            ch=ajouter_tache(ch)
        elif choix == 2:
            afficher(ch)   
        elif choix == 3:
            rechercher(ch)
        elif choix == 4:
            ch = modifier_tache(ch)
        elif choix == 5:
            ch = supprimer_tache(ch)
        else:
            print("Choix invalide !")
       
#--- PROGRAMME PRINCIPALE ---
n = saisir_N()
ch = saisir_les_taches(n)
service(ch)