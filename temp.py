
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