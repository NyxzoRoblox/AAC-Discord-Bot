# Pixie (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Pixie)

enemy = {
    "name": "Pixie",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Pixie",
    "caption": "I asked for a healer and got FAAAAAAH Tinkerbell",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "The Forest - Normal Encounters",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "11-15",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1-4",
    "dodge_chance": "Can't Dodge",
    "block_chance": "Can't Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Pixie Dust", "Red Flower", "Gold: 19-20", "XP: 10-12"],
    "passives": [],
    "moves": [
        {
            "name": "Dust Bolt",
            "damage": "3",
            "type": "Psychic",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Wonderous Lights",
            "damage": "5",
            "type": "Psychic",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "5",
            "effects": "Wonder - 3",
        },
        {
            "name": "Magic Dust",
            "healing": "6 + 3% Maxheal",
            "target": "Single Ally",
            "energy": "1",
            "cooldown": "3",
            "notes": "*Only used if a party member is injured, regardless of HP missing.",
        },
    ],
}
