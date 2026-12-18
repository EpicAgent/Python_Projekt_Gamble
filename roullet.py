import random
import Bank
kontostand = Bank.kontostand

#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"


def roulette_color():
    color_num = random.randint(1, 37)
    if color_num < 18:
        color = "rot"
    else:
        color = "schwarz"
    return color


def roulette_nummer():
    number = random.randint(0, 36)
    return number


def roulette_gerade():
    if roulette_nummer() % 2 == 0:
        gerade = "1"
    else:
        gerade = "2"
    return gerade


def bet_color():
    print(W +"\n+-----------+-----------+-----------+")
    color_bet = input(W +"Setzt du auf Schwarz oder Rot? \n"+ B).lower()
    while True:
        if color_bet in ("rot", "schwarz"): 
            print(W +"+-----------+-----------+-----------+\n")
            return color_bet
        else:
            color_bet = input("Rot oder Schwarz:\n"+ B).lower()


def bet_number():
    print(W +"\n+-----------+-----------+-----------+")
    while True:
        number_bet = input("Gib eine nummer zwischen 0 und 36 ein:\n"+ B)
        try:
            number_bet = int(number_bet)
            if number_bet < 37 and number_bet >= 0:
                print(W +"+-----------+-----------+-----------+\n")
                return number_bet
            else:
                continue  
        except:
            number_bet = input(W +"Gib eine Nummer zwischen 0 und 36 ein:\n"+ B)

def bet_gerade():
    print(W +"\n+-----------+-----------+-----------+")
    while True:
        gerade_bet = input(W +"Gib 1 für Gerade ein\nGib 2 für Ungerade ein\n"+ B)
        if gerade_bet == "1" or gerade_bet == "2":
            print(W +"+-----------+-----------+-----------+\n")
            return gerade_bet
        else:
            continue

def bet_amount():
    global bet_anz
    while True:
        print(W +"\n+-----------+-----------+-----------+")
        bet_anz = input(W +"Wie viel willst du wetten?\n" + G +"Vermögen:" + str(kontostand) + "\n"+ B)
        try :
            bet_anz = int(bet_anz)
            if bet_anz > kontostand:
                print(R +"Zu wenig Geld um dass zu setzen\n")
                continue
            elif bet_anz >0:
                print(W +"+-----------+-----------+-----------+\n")
                return bet_anz
            else:
                print(R+"Bitte geben sie eine gültige Zahl ein")
                continue
        except:
            print(R +"Bitte gib eine Ganze Zahl ein:\n")


def bet():
    global kontostand
    if kontostand < 1:
        print(R + "Kein Geld mehr zur Verfügung!" + W)
        return
    print(R)
    bet_amount()
    bet_y = 0
    win = 0
    on_what = 0
    gewinn = 0

    print(W +"\n+-----------+-----------+-----------+")
    on_what = input(W +"Auf Farbe wetten: 1 \nAuf zahl setzen: 2\nWetten ob die zahl Gerade ist: 3\n"+ B)
    print(W +"+-----------+-----------+-----------+\n")
    if on_what == "1":
        bet_y = 1
        if bet_color() == roulette_color():
            gewinn = bet_anz 
            win = 0
        else:
            gewinn = bet_anz - (bet_anz  * 2)
            win = 1
    elif on_what == "2":
            bet_y = 1
            if roulette_nummer() ==   bet_number():
               gewinn = (bet_anz * 36) - bet_anz
               win = 0
            else:
                    gewinn = bet_anz - (bet_anz  * 2)
                    win = 1
    elif on_what == "3":
        bet_y = 1
        if bet_gerade() == roulette_gerade():
             gewinn = bet_anz
             win = 0
        else:
                    gewinn = bet_anz - (bet_anz  * 2)
                    win = 1
    if bet_y == 0:
        print(R +"Setze auf etwas")           
        bet()
    else:
        kontostand = gewinn + kontostand
        print(W +"\n+-----------+-----------+-----------+")
        if win == 0:
           print(G +"Sie haben Gewonnen: " + str(gewinn) + "\nGeld insgesamt: " + str(kontostand)) 
           Bank.money_save[Bank.name] = kontostand
           Bank.save_data()
        else:
           print(R +"Sie haben Verloren: " + str(gewinn) + "\nGeld insgesamt: " + str(kontostand)) 
           Bank.money_save[Bank.name] = kontostand
           Bank.save_data()
        print(W +"+-----------+-----------+-----------+\n")
        again = input(W +"Nochmalspielen: 1\n Zurück ins Menu: 2\n"+ B)
        while True:
            if again == "1":
                print(W +"+-----------+-----------+-----------+\n")
                bet()
                break
            elif again == "2":
                print(W +"+-----------+-----------+-----------+\n")
                break
            else:
                again = input(R +"Ungültige eingabe gib 1 oder 2 ein: \n"+ B)

def start():
    global kontostand
    kontostand = Bank.kontostand
    bet()




