import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from battle import battle, Player, Enemy

def test_drop():
    player = Player()
    ennemie = Enemy(10, 10, drop="test")
    value = battle(player, ennemie, 0)
    assert player.inventory[0] == "test" and player.inventory[1] is None and value

def test_gold():
    player = Player()
    ennemie = Enemy(10, 10, gold=10)
    battle(player, ennemie, 0)
    assert player.gold == 10

def test_player_hp_when_attack():
    player = Player()
    ennemie = Enemy(10, 10)
    battle(player, ennemie, 0)
    assert player.hp == 10

def test_ennemie_hp_when_attacked_1():
    player = Player()
    ennemie = Enemy(8, 10)
    battle(player, ennemie, 0)
    assert ennemie.hp == 0

def test_ennemie_hp_when_attacked_2():
    player = Player()
    ennemie = Enemy(12, 10)
    battle(player, ennemie, 0)
    assert ennemie.hp == 2

def test_ennemie_hp_when_attack():
    player = Player()
    ennemie = Enemy(10, 10)
    battle(player, ennemie, 1)
    assert ennemie.hp == 10

def test_player_hp_when_attacked_1():
    player = Player(8)
    ennemie = Enemy(10, 10)
    battle(player, ennemie, 1)
    assert player.hp == 0

def test_player_hp_when_attacked_2():
    player = Player(12)
    ennemie = Enemy(10, 10)
    battle(player, ennemie, 1)
    assert player.hp == 2