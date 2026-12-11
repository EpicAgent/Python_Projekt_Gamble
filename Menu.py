#Anfangs Nachrichten für Terminal
import Bank

#Funktionen
def anfangs_begrüssung():
    print("Herzlich willkommen im Casino!")
    print(f"Ihr Kontostand beträgt: {Bank.kontostand_anfang} CHF")
    print("\nBitte wählen sie aus, was sie als nächstes Spielen möchten:")
    korrekte_spielauswahl_überprüfung()


def korrekte_spielauswahl_überprüfung():
    Spielauswahl=input("Drücken sie die Taste:\"1\" für Roulette.\nDrücken sie die Taste: \"2\" für die Slot-Maschine.\nDrücken sie \"x\" um das Spiel zu verlassen")
    try:
        Spielauswahl=Spielauswahl.lower().strip()
    except:
        pass
    while True:
        if Spielauswahl in ("1", "2","x"):
            break
        else:
            print("\nDie Eingabe war ungültig, bitte geben sie drücken sie eine gültige Taste!")
            Spielauswahl=input("Drücken sie die Taste:\"1\" für Roulette.\nDrücken sie die Taste: \"2\" für die Slot-Maschine.\nDrücken sie \"x\" um das Spiel zu verlassen")
            continue

#Code Ausführung
anfangs_begrüssung()
