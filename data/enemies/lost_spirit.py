# Lost Spirit (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Lost_Spirit)

enemy = {
    "name": "Lost Spirit",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Lost_Spirit",
    "caption": "found a strange spirit when",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters\nA Lone Spirit",
    "enemy_type": "Ethereal",
    "hp": {
        "solo": "17",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Ectoplasm", "Fluorescent Flower", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Ghostly Swipe",
            "damage": "4.2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Wail",
            "damage": "2.6",
            "type": "Thunder",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Doom - 5, Fear - 1",
        },
    ],
}
