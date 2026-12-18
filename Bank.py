import json
import os



#Farben variabeln
G, R, B, GE, M, W, E = "\033[32m", "\033[31m", "\033[34m", "\033[33m", "\033[35m", "\033[37m", "\033[0m"
bank_dir = "user_money_folder"
file_path = os.path.join(bank_dir, "user_money.json")
basekontostand = 5000

print(B)
os.makedirs(bank_dir, exist_ok=True)

if os.path.exists(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            loaded = json.load(file)
            money_save = loaded if isinstance(loaded, dict) else {"user": 100}
    except json.decoder.JSONDecodeError:
        money_save = {"user": 100}
else:
    money_save = {"user": 100}


def save_data():
    global kontostand
    with open(file_path, "w") as file:
        json.dump(money_save, file, indent=4)
    kontostand = money_save[name]
   
def login():
    global kontostand
    global name
    while True:
        print(W +"\n+-----------+-----------+-----------+")
        antwort = input(W +"Login: 1\nNeuer Account: 2\nAccount Löschen: 3\n" + B).strip().lower()
        if antwort == "1":
           name = input(W +"Name:\n"+ B).strip()
           if name in money_save:
                kontostand = money_save[name]
                break
                
           else:
                 print(R +"User existiert nicht")
                 print(W +"+-----------+-----------+-----------+\n")

        elif antwort == "2":
            new_user = input(W +"Bitte gib deinen Namen ein:\n"+ B).strip()
            if not new_user:
                print(R +"Name darf nicht leer sein!")
                continue
            name = new_user
            kontostand = basekontostand
            money_save[name] = kontostand
            save_data()
            print(W +"+-----------+-----------+-----------+\n")
            break

        elif antwort == "3":
            #Mithilfe von KI verbessert, war zu unfähig den Bug zu fixen :(
            name = input(W +"Name:\n"+ B).strip()
            if name in money_save:
                del money_save[name]
                with open(file_path, "w", encoding="utf-8") as file:
                    json.dump(money_save, file, indent=4)
            else:
                print(R +"User existiert nicht")
                print(W +"+-----------+-----------+-----------+\n")
        else:
            print(R +"Bitte geben Sie eine gültige Eingabe ein!")
            print(W +"+-----------+-----------+-----------+\n")

