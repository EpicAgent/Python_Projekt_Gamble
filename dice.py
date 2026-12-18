import Bank
import random


#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"

kontostand = Bank.kontostand

def Einsatz_Überprüfung():
    global kontostand
    global einsatz
    while True:
        print(W +"+-----------+-----------+-----------+\n")
        weiterspielen = input(W +"Möchten sie Spielen? (y/n)\n"+ B).lower().strip()
        if weiterspielen == "y":
            if int(kontostand) > 0:
                while True:
                    einsatz = input(W +"Wie viel willst du wetten?\n" + G +"Vermögen:" + str(kontostand) + "\n"+ B)
                    try:
                        einsatz=int(einsatz)
                    except:
                        print(R +"Ihr Einsatz ist ungültig!")
                        continue
                    if einsatz > 0:
                        if einsatz <= kontostand:
                            kontostand-=einsatz
                            return True
                        else:
                            print(R +"Ihr Kontostand ist nicht ausreichend!")
                            continue
                    else:
                        print(R +"Ihr Einsatz darf nicht negativ sein!")
            else:
                print(R +"Sie haben kein Geld mehr zur verfügung!")
                print(W +"+-----------+-----------+-----------+\n")
                return False
                
        elif weiterspielen == "n":
            print(W +"Auf wiedersehen!")
            print("+-----------+-----------+-----------+\n")
            return False
        else:
            print(R +"Die Eingabe war ungültig!")
            continue

def wette():
    global gewinn
    while True:
        print(W +"+-----------+-----------+-----------+")
        würfel = input("Von 1 bis 6 was wird gewürfelt?\n"+ B)
        würfel_check = random.randint(1, 6)
        if würfel in ("1","2","3","4","5", "6"):
            print(f"{G}Gewürfelt:{würfel_check}")
            if int(würfel) == würfel_check:
                gewinn = einsatz*6
                return True
            else:
                gewinn = -einsatz
                return False
        else:
            print(R +"Ihre Eingabe ist ungültig!")
            print(W +"+-----------+-----------+-----------+\n")
            continue



def gewinn_rückgabe():
    global kontostand
    if wette():
        kontostand+=gewinn
        print(W +"\n+-----------+-----------+-----------+")
        print(G +"Sie haben Gewonnen: " + str(gewinn-einsatz) + "\nGeld insgesamt: " + str(kontostand)) 
        print(W +"+-----------+-----------+-----------+\n")
        Bank.money_save[Bank.name] = kontostand
        Bank.save_data()
    else:
        print(W +"\n+-----------+-----------+-----------+")
        print(R +"Sie haben Verloren: " + str(gewinn) + "\nGeld insgesamt: " + str(kontostand)) 
        print(W +"+-----------+-----------+-----------+\n")
        Bank.money_save[Bank.name] = kontostand
        Bank.save_data()

def spiel_dice():
    global kontostand
    kontostand = Bank.kontostand
    print(M)
    while Einsatz_Überprüfung():
        gewinn_rückgabe()