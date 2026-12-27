from random import randint
import requests
from datetime import datetime, timedelta

class Pokemon:
    pokemons = {}

    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer   
        self.pokemon_number = randint(1, 1000)

        self.img = self.get_img()
        self.name = self.get_name()
        self.type = self.get_type()

        self.hp = randint(50, 100)
        self.power = randint(10, 30)
        self.level = 1
        self.feed_count = 0
        self.achiv = "нет"
        self.last_feed_time = datetime.now() - timedelta(seconds=30)

        if randint(1, 5) == 1:
            self.hp += 100
            self.power += 20
            self.achiv = "Поймал редкого покемона!"

        Pokemon.pokemons[pokemon_trainer] = self

    def get_img(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["sprites"]["other"]["official-artwork"]["front_default"]
        else:
            return "https://githubusercontent.com"

    def get_name(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data['forms'][0]['name']
        else:
            return "Pikachu"

    def get_type(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data['types'][0]['type']['name']
        else:
            return "normal"

    def feed(self, feed_interval=20, hp_increase=10):
        current_time = datetime.now()
        delta_time = timedelta(seconds=feed_interval)
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.feed_count += 1
            self.last_feed_time = current_time
            
            if self.feed_count % 3 == 0:
                self.level += 1
                self.power += 5
                if self.level == 3:
                    self.achiv = "Достиг 3 уровня!"
                return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}, уровень вырос до {self.level}!"
            
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {self.last_feed_time + delta_time}"

    def attack(self, enemy):
        if isinstance(enemy, Wizard):
            if randint(1, 5) == 1:
                return "Покемон-волшебник применил щит в сражении"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}\nЗдоровье @{enemy.pokemon_trainer} теперь {enemy.hp}"
        else:
            enemy.hp = 0
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}!"

    def info(self):
        return f"Имя покемона: {self.name}\nТип: {self.type}\nЗдоровье: {self.hp}\nСила: {self.power}\nУровень: {self.level}\nДостижение: {self.achiv}"

    def show_img(self):
        return self.img


class Wizard(Pokemon):
    def feed(self, feed_interval=10, hp_increase=15):
        return super().feed(feed_interval, hp_increase)


class Fighter(Pokemon):
    def attack(self, enemy):
        super_power = randint(5, 15)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return result + f"\nБоец применил супер-атаку силой:{super_power}"

    def feed(self, feed_interval=20, hp_increase=20):
        return super().feed(feed_interval, hp_increase)






    def info(self):
        return f"Имя покемона: {self.name}\nТип: {self.type}\nЗдоровье: {self.hp}\nСила: {self.power}\nУровень: {self.level}\nДостижение: {self.achiv}"

    def show_img(self):
        return self.img
