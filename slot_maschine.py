import Bank
import random
kontostand = 5000
walzen = []
#erstellen von einzelnen Walzen Elementen
elemente_in_walze = {"Zitrone": 3, "Erbeere": 3, "Kirsche": 3, "Bar": 2, "Sieben" : 1}
for element in elemente_in_walze.keys():
    anzahl = elemente_in_walze[element]
    for a in range(0, anzahl):
        walzen.append(element)

#Funktionen
def Einsatz_Überprüfung():
    global kontostand
    if kontostand > 0:
        while True:
            einsatz = input("Geben sie ihren gewünschten Einsatz ein:")
            try:
                einsatz=int(einsatz)
            except:
                print("Ihr Einsatz ist ungültig!")
                continue
            if einsatz <= kontostand:
                kontostand-=einsatz
                return True
            else:
                print("Ihr Kontostand ist nicht ausreichend!")
                continue
    else:
        return False

def slot_maschine_durchlauf(anzahl_walzen=3):
    ergebnis = []
    for a in range(anzahl_walzen):
        ergebnis.append(random.choice(walzen))
    return ergebnis

def ausgabe_slot(ergebnis):
    gezogene_symbole = ergebnis
    s1, s2, s3 = gezogene_symbole
    print("\n+-----------+-----------+-----------+")
    print(f"| {s1:^9} | {s2:^9} | {s3:^9} |")
    print("+-----------+-----------+-----------+")


        

#Spielverlauf
if Einsatz_Überprüfung():
    ausgabe_slot(slot_maschine_durchlauf())


