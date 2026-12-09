def saisir1():
    while True:
        try:
            n = int(input("donner le nombre des taches : "))
            if n >= 0:
                return n
            else:
                print("le nombre doit etre positif !")
        except ValueError:
            print("erreur : donner un nombre entier !")

def saisir_texte(message):
    while True:
        texte = input(message).strip()
        if texte != "":
            return texte
        print("erreur : le texte ne doit pas etre vide !")

def saisir2(n):
    liste = []
    for i in range(n):
        tache = saisir_texte("Donner la tache N°" + str(i+1) + " : ")
        liste.append([tache, "non terminee"])
    return liste

def saisir_numero(message, maximum):
    while True:
        try:
            numero = int(input(message))
            if 1 <= numero <= maximum:
                return numero
            else:
                print("numero invalide")
        except ValueError:
            print("erreur : donner un nombre entier !")

def ajouter(liste):
    tache = saisir_texte("donner la nouvelle tache : ")
    liste.append([tache, "non terminee"])
    print("Ajout avec succes !")
    return liste

def afficher(liste):
    print("\n------ VOILA VOTRE LISTE ------")
    if len(liste) == 0:
        print("aucune tache")
    else:
        for i in range(len(liste)):
            print(i+1, "-", liste[i][0], ":", liste[i][1])
def rechercher(liste):
    if len(liste) == 0:
        print("aucune tache a rechercher")
    else:
        numero = saisir_numero("donner le N° de la tache : ", len(liste))
        print("la tache existe :", liste[numero-1][0])

def saisir_choix():
    while True:
        try:
            choix = int(input("taper votre commande : "))
            if 0 <= choix <= 8:
                return choix
            else:
                print("choix invalide !")
        except ValueError:
            print("Erreur : redonner un nombre entier !")

def commande(liste):
    while True:
        print("\n========== MENU ==========")
        print("0 : Quitter")
        print("1 : Afficher")
        print("2 : Ajouter")
        print("3 : Rechercher")
        choix = saisir_choix()
        match choix:
            case 1:
                afficher(liste)
            case 2 :
                ajouter(liste)
            case 3:
                rechercher(liste)
            case 0 :
                print("Au revoir !")
                break
    return liste


#pp
n = saisir1()
liste = saisir2(n)
liste = commande(liste)
 

