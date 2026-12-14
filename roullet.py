import random

money_ins = 100
number = 0
color = ""
gerade = ""
color_bet = ""
end = 0
number_bet = 0



def roulette_color():
    global color
    color_num = random.randint(0, 37)
    if 1 < color_num < 18:
        color = "red"
    elif color_num == 0:
        color = "green"
    else:
        color = "black"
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
    color_bet = input("Are you betting on Red or Black? ").lower()
    while True:
        if color_bet == "red" or color_bet == "black": 
            return color_bet
            break
        else:
            print("Enter red or black")


def bet_number():
    number_bet = input("Gib eine nummer zwischen 0 und 36 ein: ")
    while True:
        try:
            number_bet = int(number_bet)
            return number_bet
            break
        except:
            print("Enter a number")


def bet_gerade():
    gerade_bet = input("Gib 1 für Gerade ein\nGib 2 für Ungerade ein")
    while True:
        if gerade_bet == "1" or gerade_bet == "2":
            return gerade_bet
            break
        else:
            print("Gib 1 oder 2 ein")

def bet_amount():
    global bet_anz
    while True:
        bet_anz = input("How much do you Wanna Bet? ")
        try :
            bet_anz = int(bet_anz)
            if bet_anz > money_ins:
                print("Not enaugh Money for This bet")
            else:
                return bet_anz
                break
        except:
            print("Bitte gib eine Ganze Zahl ein.")


def bet():
    bet_amount()
    bet_y = 0
    on_what = input("Bet on Color: 1 \nBet on Number: 2\nBet if it is Equal or Not: 3\n")
    if on_what == "1":
        bet_color()
        bet_y = 1
        if color == color_bet:
            bet_win = bet_anz * 2
            win = 0
        else:
            bet_win = bet_anz - (bet_anz  * 2)
            win = 1
    elif on_what == "2":
            bet_number()
            bet_y = 1
            if number == number_bet:
               bet_win = bet_anz * 36
               win = 0
            else:
                    bet_win = bet_anz - (bet_anz  * 2)
                    win = 1
    elif on_what == "3":
        bet_gerade()
        bet_y = 1
        if bet_gerade == gerade:
             bet_win = bet_anz * 2
             win = 0
        else:
                    bet_win = bet_anz - (bet_anz  * 2)
                    win = 1
    if bet_y == 0:
        print("Please bet on something")           
        bet()
    else:
        global money_ins
        money_ins += bet_win
        if win == 0:
           print("You Won: " + str(bet_win) + "\nMoney overall: " + str(money_ins))
        else:
           print("You Lost: " + str(bet_win) + "\nMoney overall: " + str(money_ins)) 

bet()







