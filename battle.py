from player import Player
from enemy import Enemy

def battle(attacker, attacked):
    attacked.hp = max(0, attacked.hp - attacker.atk)