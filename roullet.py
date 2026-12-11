import random
number = 0
color = ""
gerade = False
color_bet = ""
end = 0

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
       gerade = True
   else:
       gerade = False
   return gerade
def bet_color():
   global color
   color_bet = input("Are you betting on Red or Black? ").lower()
   global end
   if color_bet in ["red"]:
       end = 1
       if color_bet == color:
           return "color_win"
       else:
           return "color_lose"
   elif color_bet in ["black"]:
       end = 1
       if color_bet == color:
           return "color_win"
       else:
           return "color_lose"
   else:
       print("Enter red or black")

def bet_number():
   global number
   number_bet = input("Enter a number to bet on: ")
   if int(number_bet) == number:
       return "number_win"
       end = 2
       return number_bet
   else:
       return "number_lose"