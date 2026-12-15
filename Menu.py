#Anfangs Nachrichten für Terminal
import Bank
import slot_maschine

#Funktionen
def anfangs_begrüssung():
    print("Herzlich willkommen im Casino!")
   # print(f"Ihr Kontostand beträgt: {Bank.kontostand_anfang} CHF"
    korrekte_spielauswahl_überprüfung()

def erneut_spielen_frage():
    while True:
        antwort = input("Möchten sie ein anderes Spiel spielen? (y/n)").lower().strip()
        if antwort in ["y", "n"]:
            if antwort == "y":
                return True
            else:
                print("Schönen Tag noch!")
                return False
        else:
            print("Bitte geben sie eine gültige Eingabe ein!")
            continue


def korrekte_spielauswahl_überprüfung():
    while True:
        print("\nBitte wählen sie aus, was sie als nächstes Spielen möchten:")
        Spielauswahl = input(
            'Drücken sie die Taste: "1" für Roulette.\n'
            'Drücken sie die Taste: "2" für die Slot-Maschine.\n'
            'Drücken sie "x" um das Spiel zu verlassen: '
        ).lower().strip()

        if Spielauswahl == "1":
            print("Roulette wird gestartet...")
            
        elif Spielauswahl == "2":
            slot_maschine.spiel_slot_maschine()
        elif Spielauswahl == "x":
            print("Schönen Tag noch!")
            break
        else:
            print("\nDie Eingabe war ungültig, bitte drücken sie eine gültige Taste!")
            continue

        if not erneut_spielen_frage():
            break

#Code Ausführung
anfangs_begrüssung()
