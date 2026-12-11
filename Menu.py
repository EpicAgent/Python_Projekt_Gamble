#Anfangs Nachrichten für Terminal
import Bank
print("Herzlich willkommen im Casino!")
print(f"Ihr Kontostand beträgt: {Bank.kontostand_anfang} CHF")
print("\nBitte wählen sie aus, was sie als nächstes Spielen möchten:")
Spielauswahl=input("Drücken sie die Taste:\"1\" für Roulette.\nDrücken sie die Taste: \"2\" für die Slot-Maschine.\nDrücken sie \"x\" um das Spiel zu verlassen")

#Korrekte Eingabe Prüfung