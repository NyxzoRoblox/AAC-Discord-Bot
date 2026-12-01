# Pebble (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Pebble)

enemy = {
    "name": "Pebble",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Pebble",
    "caption": "Why does a ROCK out of everyone have beef with us?",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Forest - Normal Encounters and Wizard Tower\nMines - Normal Encounters",
    "enemy_type": "Construct",
    "hp": {
        "solo": "9-14",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1-4",
    "dodge_chance": "Cannot Dodge",
    "block_chance": "Cannot Block",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": ["Rock Fragments", "Metal Scrap", "Spell Scroll: Summon Pebble", "Gold: 3-6", "XP: 8-11"],
    "passives": [],
    "moves": [
        {
            "name": "Boulder Bump",
            "damage": "3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
    ],
}
