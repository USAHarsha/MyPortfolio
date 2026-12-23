#!/usr/bin/env python3
"""Python Mini Game Suite

Originally a simple number guessing game, this script has been
upgraded to include a text-based adventure with combat, items,
and multiple rooms. Players can still play the guessing game or
enter the adventure by choosing from the main menu.
"""

import random
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional


# ---------------------------------------------------------------------------
# core utilities
# ---------------------------------------------------------------------------

def prompt(msg: str) -> str:
    return input(msg).strip().lower()


# ---------------------------------------------------------------------------
# number guessing game (original)
# ---------------------------------------------------------------------------

def number_guessing_game():
    """Run a single round of the number guessing game."""
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\nI'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            guess = int(prompt(f"Attempt {attempts + 1}: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            break
    else:
        print(f"Sorry, you've used all your attempts. The number was {number}.")


# ---------------------------------------------------------------------------
# adventure game definitions
# ---------------------------------------------------------------------------

@dataclass
class Room:
    description: str
    exits: Dict[str, "Room"] = field(default_factory=dict)
    monster: Optional["Monster"] = None
    item: Optional[str] = None

    def look(self) -> None:
        print(self.description)
        if self.monster and self.monster.is_alive():
            print(f"A {self.monster.name} is here!")
        if self.item:
            print(f"You see a {self.item} lying on the ground.")


@dataclass
class Monster:
    name: str
    hp: int
    damage: int

    def is_alive(self) -> bool:
        return self.hp > 0

    def attack(self, player: "Player") -> None:
        dmg = random.randint(1, self.damage)
        print(f"{self.name} attacks you for {dmg} damage.")
        player.hp -= dmg


@dataclass
class Player:
    hp: int = 20
    inventory: List[str] = field(default_factory=list)

    def is_alive(self) -> bool:
        return self.hp > 0

    def attack(self, monster: Monster) -> None:
        dmg = random.randint(1, 6)
        print(f"You strike the {monster.name} for {dmg} damage.")
        monster.hp -= dmg


def build_world() -> Room:
    # create rooms
    foyer = Room("You are in the foyer of a spooky mansion.")
    hall = Room("A grand hall stretches before you. There are portraits on the walls.")
    kitchen = Room("A dusty kitchen with broken plates.")
    cellar = Room("A dark cellar where you can smell something foul.")

    # connect rooms
    foyer.exits = {"north": hall}
    hall.exits = {"south": foyer, "east": kitchen, "down": cellar}
    kitchen.exits = {"west": hall}
    cellar.exits = {"up": hall}

    # place monsters and items
    hall.monster = Monster("ghost", hp=10, damage=4)
    kitchen.item = "healing potion"
    cellar.monster = Monster("rat", hp=6, damage=2)

    return foyer


def adventure_game():
    """Main loop for the text-based adventure."""
    player = Player()
    current = build_world()

    print("\nWelcome to the Mansion Adventure!")
    print("Type 'help' for a list of commands. Escape with 'quit'.")

    while player.is_alive():
        cmd = prompt("\n> ")
        if cmd in ("quit", "exit"):
            print("You decide to leave the adventure. Farewell!")
            break
        elif cmd == "help":
            print("Commands: north, south, east, west, up, down, look, inventory, get <item>, fight, hp")
        elif cmd in current.exits:
            current = current.exits[cmd]
            current.look()
        elif cmd.startswith("get "):
            item = cmd.split(" ", 1)[1]
            if current.item == item:
                player.inventory.append(item)
                print(f"You pick up the {item}.")
                current.item = None
            else:
                print("There's no such item here.")
        elif cmd == "look":
            current.look()
        elif cmd == "inventory":
            print("Inventory:", ", ".join(player.inventory) if player.inventory else "empty")
        elif cmd == "hp":
            print(f"Your HP: {player.hp}")
        elif cmd == "fight":
            if current.monster and current.monster.is_alive():
                combat(player, current.monster)
                if not current.monster.is_alive():
                    print(f"You defeated the {current.monster.name}!")
                    current.monster = None
            else:
                print("There's nothing to fight here.")
        else:
            print("I don't understand that command.")

        if player.hp <= 0:
            print("You have been slain. Game over.")
            break


def combat(player: Player, monster: Monster) -> None:
    """Simple turn-based combat between player and monster."""
    while player.is_alive() and monster.is_alive():
        player.attack(monster)
        if monster.is_alive():
            monster.attack(player)
    if player.hp <= 0:
        print("The monster has defeated you...")
    elif monster.hp <= 0:
        print(f"The {monster.name} collapses.")


# ---------------------------------------------------------------------------
# entry point
# ---------------------------------------------------------------------------

def main():
    print("Welcome to the Python Mini Game Suite!")
    while True:
        print("\nPlease choose a game:")
        print("1) Number Guessing")
        print("2) Mansion Adventure")
        print("3) Quit")
        choice = prompt("> ")
        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            adventure_game()
        elif choice == "3" or choice in ("q", "quit", "exit"):
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid selection, try again.")


if __name__ == "__main__":
    main()
