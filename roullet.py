import random
import Bank
kontostand = Bank.kontostand
number = 0
color = ""
gerade = ""
color_bet = ""
end = 0



#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"


def roulette_color():
    global color
    color_num = random.randint(1, 37)
    if 1 < color_num < 18:
        color = "rot"
    else:
        color = "schwarz"
    return color


def roulette_nummer():
    global number
    number = random.randint(0, 37)
    return number


def roulette_gerede():
    global gerade
    if number % 2 == 0:
        gerade = "1"
    else:
        gerade = "2"
    return gerade


def bet_color():
    print("\n+-----------+-----------+-----------+")
    color_bet = input("Setzt du auf Schwarz oder Rot? \n").lower()
    while True:
        if color_bet == "rot" or color_bet == "schwarz": 
            print("+-----------+-----------+-----------+\n")
            return color_bet
            break
        else:
            color_bet = input("Rot oder Schwarz:\n").lower()


def bet_number():
    global number_bet
    print("\n+-----------+-----------+-----------+")
    number_bet = input("Gib eine nummer zwischen 0 und 36 ein:\n")
    while True:

        try:
            number_bet = int(number_bet)
            if number_bet < 37 and number_bet > 0:
                print("+-----------+-----------+-----------+\n")
                return number_bet
                break   
        except:
            number_bet = input("Gib eine Nummer zwischne 0 und 37 ein:\n")

def bet_gerade():
    print("\n+-----------+-----------+-----------+")
    gerade_bet = input("Gib 1 für Gerade ein\nGib 2 für Ungerade ein\n")
    while True:
        if gerade_bet == "1" or gerade_bet == "2":
            print("+-----------+-----------+-----------+\n")
            return gerade_bet
            break
        else:
            print("Gib 1 oder 2 ein")

def bet_amount():
    global bet_anz
    while True:
        print("\n+-----------+-----------+-----------+")
        bet_anz = input("Wie viel willst du wetten?\nVermögen:" + str(kontostand) + "\n")
        try :
            bet_anz = int(bet_anz)
            if bet_anz > kontostand:
                print("Zu wenig Geld um dass zu setzen\n")
            else:
                print("+-----------+-----------+-----------+\n")
                return bet_anz
                break
        except:
            print("Bitte gib eine Ganze Zahl ein:\n")


def bet():
    print(R)
    bet_amount()
    bet_y = 0
    on_what = 0
    gewinn = 0
    print("\n+-----------+-----------+-----------+")
    on_what = input("Auf Farbe wetten: 1 \nAuf zahl setzen: 2\nWetten ob die zahl Gerade ist: 3\n")
    print("+-----------+-----------+-----------+\n")
    if on_what == "1":
        bet_color()
        bet_y = 1
        if color == color_bet:
            gewinn = bet_anz 
            win = 0
        else:
            gewinn = bet_anz - (bet_anz  * 2)
            win = 1
    elif on_what == "2":
            bet_number()
            bet_y = 1
            if number == number_bet:
               gewinn = (bet_anz * 36) - bet_anz
               win = 0
            else:
                    gewinn = bet_anz - (bet_anz  * 2)
                    win = 1
    elif on_what == "3":
        bet_gerade()
        bet_y = 1
        if bet_gerade == gerade:
             gewinn = bet_anz
             win = 0
        else:
                    gewinn = bet_anz - (bet_anz  * 2)
                    win = 1
    if bet_y == 0:
        print("Setze auf etwas")           
        bet()
    else:
        global kontostand
        kontostand = gewinn + kontostand
        print("\n+-----------+-----------+-----------+")
        if win == 0:
           print("Sie haben Gewonnen: " + str(gewinn) + "\nGeld insgesamt: " + str(kontostand)) 
           Bank.money_save[Bank.name] = kontostand
           Bank.save_data()
        else:
           print("Sie haben Verloren: " + str(gewinn) + "\nGeld insgesamt: " + str(kontostand)) 
           Bank.money_save[Bank.name] = kontostand
           Bank.save_data()
        print("+-----------+-----------+-----------+\n")
        again = input("Willst du nochmal spielen y/n: \n")
        while True:
            if again == "y":
                print("+-----------+-----------+-----------+\n")
                bet()
                break
            elif again == "n":
                print("+-----------+-----------+-----------+\n")
                break
            else:
                again = input("Gib y oder n ein: \n")






