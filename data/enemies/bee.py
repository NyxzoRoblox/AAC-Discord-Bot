# Bee (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Bee)

enemy = {
    "name": "Bee",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Bee",
    "caption": "“According to all known laws of poison, there is no way that a bee should be able to poison this much.",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "?",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "?",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "4-5",
    "dodge_chance": "?",
    "block_chance": "Cant Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Honey", "Stinger", "Spell Scroll: Rain of Stingers", "Gold: 23", "XP: 15"],
    "passives": [],
    "moves": [
        {
            "name": "Sting",
            "damage": "3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison - 1",
        },
        {
            "name": "Stinger Burst",
            "damage": "2.5*3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison - 1 per hit.",
        },
        {
            "name": "Bee Driller",
            "damage": "5.2*4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "effects": "Poison - 1 per hit.",
        },
    ],
}
