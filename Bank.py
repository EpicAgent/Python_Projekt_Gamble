import json
import os

bank_dir = "user_money_folder"
file_path = os.path.join(bank_dir, "user_money.json")

os.makedirs(bank_dir, exist_ok=True)

if os.path.exists(file_path):
    try:
        with open(file_path, "r") as file:
            users_dict = json.load(file)
    except json.decoder.JSONDecodeError:
        users_dict = {"user": "password"}
else:
    users_dict = {"user": "password"}

with open(file_path, "w") as file:
    json.dump(bank_dir, file, indent=4)

