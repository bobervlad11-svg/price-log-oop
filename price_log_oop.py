import json
import requests
import time
from datetime import datetime

class Coin:
    def __init__(self, name):
        self.name = name
        self.records = []
        self.load()

    def add_record(self, price):
        now = datetime.now()
        date_time = now.strftime("%Y-%m-%d %H:%M:%S")  #year = %Y month = %m day = %d time = %H:%M:%S
        self.records.append({"time": date_time, "price": price})

    def show_history(self):
        if not self.records:
            print("Записей пока нет")
            return
        for record in self.records:
            print(f"{record['time']} - ${record['price']}")

    def show_stats(self):
        log = self.records
        if not log:
            print("Нет данных по этой монете")
            return
        amount = len(log)
        lowest = log[0]["price"]
        highest = log[0]["price"]
        for record in log:
            price = record["price"]    
            if price < lowest:
                lowest = price     
            if price > highest:
                highest = price
        print(f"Всего записей: {amount}")
        print(f"Минимум: ${lowest}")
        print(f"Максимум: ${highest}")

        last = log[-1]["price"]
        first = log[0]["price"]
        percent = round((last - first) / first * 100, 2)
        if percent >= 0:
            text = f"+{percent}"
        else:
            text = f"{percent}"
        print(f"Последняя: ${last}")
        print(f"Изменение: {text}%")

    def get_price(self):
        url= f"https://api.coingecko.com/api/v3/simple/price?ids={self.name}&vs_currencies=usd"
        response = requests.get(url)
        data = response.json() 
        return data[self.name]["usd"]

    def update(self):
        try:
            price = self.get_price()
            self.add_record(price)
            return True
        except KeyError:
            print(f"Не удалось получить цену {self.name}, пропускаю")
            return False

    def save(self):
        filename = f"{self.name}.json"
        with open(filename, "w") as f:
            json.dump(self.records, f)

    def load(self):
        filename = f"{self.name}.json"
        try:
            with open(filename, "r") as f:
                self.records = json.load(f)
        except FileNotFoundError:
            return 

while True:
    print("Записать цены - 1")
    print("История монеты - 2")
    print("Статистика монеты - 3")
    print("Выход - 4")
    choice = input("Выберите цыфру: ")
    if choice == "1":
        info = input("Напишите названия монет через запятую: ").lower()
        coins = [coin.strip() for coin in info.split(",") if coin.strip()]
        for coin in coins:
            c = Coin(coin)
            if c.update() is True:
                c.save()
#            else:           else: continue ничего не меняет: после if цикл и так пойдёт дальше. Блок else можно убрать целиком.
#                continue
    elif choice == "2":
        info = input("Напишите название монеты: ").lower().strip()
        c = Coin(info)
        c.show_history()
    elif choice == "3":
        info = input("Напишите название монеты: ").lower().strip()
        c = Coin(info)
        c.show_stats()
    elif choice == "4":
        break
    else:
        print("Нет такого варианта")
        continue
