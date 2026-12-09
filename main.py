import csv
FICHIER = "taches.csv"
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

def modifier(liste):
    if len(liste) == 0:
        print("aucune tache a modifier")
    else:
        numero = saisir_numero("donner le N° de la tache a modifier : ", len(liste))
        nouvelle_tache = saisir_texte("donner la nouvelle tache : ")
        liste[numero-1][0] = nouvelle_tache
        print("modification avec succes !")
    return liste

def supprimer(liste):
    if len(liste) == 0:
        print("aucune tache a supprimer.")
    else:
        numero = saisir_numero("Donner le N° de la tache a supprimer : ", len(liste))
        liste.pop(numero-1)
        print("suppression avec succes !")
    return liste

def marquer(liste):
    if len(liste) == 0:
        print("aucune tache disponible.")
    else:
        numero = saisir_numero("donner le N° de la tache terminee : ", len(liste))
        liste[numero-1][1] = "terminee"
        print("tache marquee comme terminee !")
    return liste

def sauvegarder(liste):
    f = None
    try:
        f = open(FICHIER, "w", newline="", encoding="utf-8")
        ecrivain = csv.writer(f)
        ecrivain.writerow(["Tache", "Etat"])
        for tache in liste:
            ecrivain.writerow(tache)
        f.close()
        f = None
        print("sauvegarde avec succes !")
    except (OSError, csv.Error):
        print("erreur pendant la sauvegarde !")
    finally:
        if f is not None:
            f.close()

def recharger(listee):
    liste = []
    f = None
    try:
        f = open(FICHIER, "r", encoding="utf-8")
        lecteur = csv.reader(f)
        next(lecteur, None)
        for ligne in lecteur:
            if len(ligne) == 2:
                liste.append(ligne)
        print("rechargement avec succes !")
        return liste
    except FileNotFoundError:
        print("le fichier CSV n'existe pas encore !")
        return listee
    except (OSError, csv.Error, UnicodeError):
        print("erreur pendant la lecture du fichier !")
        return listee
    finally:
        if f is not None:
            f.close()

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
        print("4 : Supprimer")
        print("5 : Marquer comme terminee")
        print("6 : Modifier")
        print("7 : Sauvegarder")
        print("8 : Recharger")
        choix = saisir_choix()
        match choix:
            case 1:
                afficher(liste)
            case 2 :
                ajouter(liste)
            case 3:
                rechercher(liste)
            case 4:
                supprimer(liste)
            case 5:
                marquer(liste)
            case 6:
                modifier(liste)
            case 7:
                sauvegarder(liste)
            case 8:
                liste = recharger(liste)
            case 0 :
                print("Au revoir !")
                break
    return liste


#pp
liste = recharger([])
if len(liste) == 0:
    n = saisir1()
    liste = saisir2(n)
liste = commande(liste)
 

