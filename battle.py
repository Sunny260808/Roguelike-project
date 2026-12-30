from player import Player
from ennemy import Enemy

def battle(player, ennemie, turn):
    if turn == 0:
        ennemie.hp = max(0, ennemie.hp - player.atk)
        player.gold += ennemie.gold
        return player.add_item(ennemie.drop)
    else:
        player.hp = max(0, player.hp - ennemie.atk)
    return True