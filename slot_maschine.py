
import Bank
import random



#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"

kontostand = Bank.kontostand
walzen = []
#erstellen von einzelnen Walzen Elementen
elemente_in_walze = {"Zitrone": 3, "Erdbeere": 3, "Kirsche": 3, "Bar": 2, "Sieben" : 1}
for element in elemente_in_walze.keys():
    anzahl = elemente_in_walze[element]
    for a in range(0, anzahl):
        walzen.append(element)

#Funktionen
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

def slot_maschine_durchlauf(anzahl_walzen=3):
    ergebnis = []
    for a in range(anzahl_walzen):
        ergebnis.append(random.choice(walzen))
    return ergebnis

def ausgabe_slot(ergebnis):
    gezogene_symbole = ergebnis
    s1, s2, s3 = gezogene_symbole
    print(W +"\n+-----------+-----------+-----------+")
    print(f"{G} | {s1:^9} | {s2:^9} | {s3:^9} |")
    print(W +"+-----------+-----------+-----------+")
    return gezogene_symbole

def gewinn_multiplikator(ergebnis):
    multiplikator=0
    gezogene_symbole = ergebnis
    s1, s2, s3 = gezogene_symbole
    if s1 == s2 and s2 == s3:
        if s1=="Sieben":
            multiplikator=100
        elif s1=="Bar":
            multiplikator=25
        elif s1=="Erdbeere":
            multiplikator=12
        elif s1=="Zitrone":
            multiplikator=8
        elif s1=="Kirsche":
            multiplikator=5
    elif (s1=="Kirsche" and s2=="Kirsche" and s3!="Kirsche") or (s1=="Kirsche" and s3=="Kirsche" and s2!="Kirsche") or (s2=="Kirsche" and s3=="Kirsche" and s1!="Kirsche"):
        multiplikator=1.5
    #Nur wenn Kirsche auf Slot 1 und nirgends sonst!
    elif s1=="Kirsche" and s2!="Kirsche" and s3!="Kirsche":
        multiplikator=1
    return multiplikator

def gewinn_rückgabe(multiplikator):
    global kontostand
    gewinn = einsatz*multiplikator
    kontostand+=gewinn
    if gewinn > 0:
        print(W +"\n+-----------+-----------+-----------+")
        print(G +"Sie haben Gewonnen: " + str(gewinn-einsatz) + "\nGeld insgesamt: " + str(kontostand)) 
        print(W +"+-----------+-----------+-----------+\n")
        Bank.money_save[Bank.name] = kontostand
        Bank.save_data()
    else:
        print(W +"\n+-----------+-----------+-----------+")
        print(R +"Sie haben Verloren: -" + str(einsatz) + "\nGeld insgesamt: " + str(kontostand)) 
        print(W +"+-----------+-----------+-----------+\n")
        Bank.money_save[Bank.name] = kontostand
        Bank.save_data()

#Spielverlauf
def spiel_slot_maschine():
    global kontostand
    kontostand = Bank.kontostand
    print(M)
    while Einsatz_Überprüfung():
        gewinn_rückgabe(gewinn_multiplikator(ausgabe_slot(slot_maschine_durchlauf())))


