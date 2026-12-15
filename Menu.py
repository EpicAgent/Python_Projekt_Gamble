#Anfangs Nachrichten für Terminal
import Bank
import slot_maschine
import roullet

#Funktionen
def anfangs_begrüssung():
    print("\nHerzlich willkommen im Casino!")
   # print(f"Ihr Kontostand beträgt: {Bank.kontostand_anfang} CHF"
    korrekte_spielauswahl_überprüfung()

def erneut_spielen_frage():
    while True:
        print("+-----------+-----------+-----------+")
        antwort = input("Möchten sie ein anderes Spiel spielen? (y/n)").lower().strip()
        if antwort in ["y", "n"]:
            if antwort == "y":
                return True
            else:
                print("Schönen Tag noch!")
                print("+-----------+-----------+-----------+\n")
                return False
        else:
            print("Bitte geben sie eine gültige Eingabe ein!")
            print("+-----------+-----------+-----------+\n")
            continue


def korrekte_spielauswahl_überprüfung():
    while True:
        print("+-----------+-----------+-----------+")
        print("Bitte wählen sie aus, was sie als nächstes Spielen möchten:")
        Spielauswahl = input(
            'Drücken sie die Taste: "1" für Roulette.\n'
            'Drücken sie die Taste: "2" für die Slot-Maschine.\n'
            'Drücken sie "x" um das Spiel zu verlassen: '
        ).lower().strip()

        if Spielauswahl == "1":
            print("+-----------+-----------+-----------+\n")
            roullet.bet()
        elif Spielauswahl == "2":
            print("+-----------+-----------+-----------+\n")
            slot_maschine.spiel_slot_maschine()
        elif Spielauswahl == "x":
            print("Schönen Tag noch!")
            print("+-----------+-----------+-----------+\n")
            break
        else:
            print("\nDie Eingabe war ungültig, bitte drücken sie eine gültige Taste!")
            print("+-----------+-----------+-----------+\n")
            continue

        if not erneut_spielen_frage():
            print("+-----------+-----------+-----------+\n")
            break

#Code Ausführung
anfangs_begrüssung()
