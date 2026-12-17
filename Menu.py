#Anfangs Nachrichten für Terminal
import Bank
Bank.login()
import roullet
import slot_maschine
import dice


#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"

#Funktionen
def anfangs_begrüssung():
    print(W + "+-----------+-----------+-----------+")
    print("Herzlich willkommen im Casino!")
    print(f"{G}Ihr Kontostand beträgt: {Bank.kontostand} CHF")
    print(W +"+-----------+-----------+-----------+\n")
    korrekte_spielauswahl_überprüfung()

    
def korrekte_spielauswahl_überprüfung():
    while True:
        print("\n+-----------+-----------+-----------+")
        print(W +"Menu:")
        Spielauswahl = input(
            G + "Vermögen: " + str(Bank.kontostand) +
            W +'\nDrücken sie die Taste: "1" für Roulette.\n'
            'Drücken sie die Taste: "2" für die Slot-Maschine.\n'
            'Drücken sie die Taste "3" um zu würfeln.\n'
            'Drücken sie die Taste "4" um den Benutzer zu ändern\n'
            'Drücken sie "x" um das Spiel zu verlassen: \n'+ B
        ).lower().strip()

        if Spielauswahl == "1":
            print(W +"+-----------+-----------+-----------+\n")
            roullet.start()
        elif Spielauswahl == "2":
            print(W +"+-----------+-----------+-----------+\n")
            slot_maschine.spiel_slot_maschine()
        elif Spielauswahl == "3":
                print(W +"+-----------+-----------+-----------+\n")
                dice.spiel_dice()
        elif Spielauswahl == "4":
            print(W +"+-----------+-----------+-----------+\n")
            Bank.login()
        elif Spielauswahl == "x":
            print("Schönen Tag noch!")
            print(W +"+-----------+-----------+-----------+\n")
            break
        else:
            print(R +"\nDie Eingabe war ungültig, bitte drücken sie eine gültige Taste!")
            print(W +"+-----------+-----------+-----------+\n")
            continue



#Code Ausführung
anfangs_begrüssung()
