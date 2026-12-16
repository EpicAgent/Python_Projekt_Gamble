#Anfangs Nachrichten für Terminal
import Bank
Bank.login()
import roullet
import slot_maschine


#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"

#Funktionen
def anfangs_begrüssung():
    print(W + "+-----------+-----------+-----------+")
    print("Herzlich willkommen im Casino!")
    print(f"{G}Ihr Kontostand beträgt: {Bank.kontostand} CHF")
    print(W +"+-----------+-----------+-----------+\n")
    korrekte_spielauswahl_überprüfung()
    
def erneut_spielen_frage():
    while True:
        print("+-----------+-----------+-----------+")
        antwort = input(W +"Möchten sie ein anderes Spiel spielen? (y/n)\n" + B).lower().strip()
        if antwort in ["y", "n"]:
            if antwort == "y":
                return True
            else:
                print(W + "Schönen Tag noch!")
                print("+-----------+-----------+-----------+\n")
                return False
        else:
            print(R + "Bitte geben sie eine gültige Eingabe ein!")
            print("+-----------+-----------+-----------+\n")
            continue


def korrekte_spielauswahl_überprüfung():
    while True:
        print("\n+-----------+-----------+-----------+")
        print(W +"Menu:\n")
        Spielauswahl = input(
            G + "Vermögen: " + str(Bank.kontostand) +
            W +'\nDrücken sie die Taste: "1" für Roulette.\n'
            'Drücken sie die Taste: "2" für die Slot-Maschine.\n'
            'Drücken sie die Taste "3" um den benutzer zu ändern\n'
            'Drücken sie "x" um das Spiel zu verlassen: \n'+ B
        ).lower().strip()

        if Spielauswahl == "1":
            print(W +"+-----------+-----------+-----------+\n")
            roullet.bet()
        elif Spielauswahl == "2":
            print(W +"+-----------+-----------+-----------+\n")
            slot_maschine.spiel_slot_maschine()
        elif Spielauswahl == "3":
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

        if not erneut_spielen_frage():
            break

#Code Ausführung
anfangs_begrüssung()
