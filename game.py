import random

class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

class Hero(Character):
    def __init__(self, name, hp, skills):
        super().__init__(name, hp)
        self.skills = skills  

    def choose_skill(self):
        print(f"\n{self.name}'s turn! Choose a skill:")
        
        index = 1
        for skill in self.skills:
            damage = self.skills[skill]
            print(f"{index}. {skill} (Damage: {damage})")
            index += 1

        choice = int(input("Enter skill number: "))
        skill_name = list(self.skills.keys())[choice - 1]
        return skill_name, self.skills[skill_name]

    def attack(self, target):
        skill_name, damage = self.choose_skill()
        target.take_damage(damage)
        print(f"{self.name} used {skill_name}! It dealt {damage} damage to {target.name}.")

class Boss(Character):
    def __init__(self, name, hp, attack_damage):
        super().__init__(name, hp)
        self.attack_damage = attack_damage

    def attack(self, heroes):
        alive_heroes = [hero for hero in heroes if hero.is_alive()]
        if not alive_heroes:
            return 
        
        target = random.choice(alive_heroes)
        target.take_damage(self.attack_damage)
        print(f"\n{self.name} attacks {target.name} for {self.attack_damage} damage!")

class Game:
    def __init__(self, heroes, boss):
        self.heroes = heroes
        self.boss = boss

    def display_status(self):
        print("\n--- Current Status ---")
        print(f"Boss {self.boss.name}: {self.boss.hp} HP")
        for hero in self.heroes:
            print(f"{hero.name}: {hero.hp} HP")

    def check_win_condition(self):
        if not self.boss.is_alive():
            print("\nVictory! The heroes have defeated the boss!")
            return True
        if not any(hero.is_alive() for hero in self.heroes):
            print("\nDefeat! The heroes have all fallen...")
            return True
        return False

    def play_turn(self):
        for hero in self.heroes:
            if hero.is_alive():
                hero.attack(self.boss)
                if not self.boss.is_alive():
                    break

        if self.boss.is_alive():
            self.boss.attack(self.heroes)

    def run(self):
        print("Welcome to Kingdom Hearts: Birth by Sleep RPG!")
        while not self.check_win_condition():
            self.display_status()
            self.play_turn()

heroes = [
    Hero("Terra", 120, {"Strike Raid": 20, "Brutal Blast": 30}),
    Hero("Mickey", 100, {"Quick Slash": 18, "Aero Blitz": 25}),
    Hero("Ventus", 90, {"Holy Light": 15, "Light Beam": 22}),
    Hero("Aqua", 95, {"Water Pulse": 17, "Magic Burst": 28})
]

boss = Boss("Master Xehanort", 300, 100)

game = Game(heroes, boss)
game.run()
