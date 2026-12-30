

class Player:

    def __init__(self, hp=10, atk=10, gold=0, inventory=None, equipment=None):
        self.hp = hp
        self.atk = atk
        self.gold = gold
        if inventory:
            self.inventory = []
            for i in range(15):
                self.inventory.append(inventory[i])
        else:
            self.inventory = [None] * 15
        if equipment:
            self.equipment = []
            for i in range(5):
                self.equipment.append(equipment[i])
        else:
            self.equipment = [None] * 15

    def add_item(self, item):
        is_in = False
        for i in range(15):
            if self.inventory[i] is None:
                self.inventory[i] = item
                is_in = True
                break
        return is_in