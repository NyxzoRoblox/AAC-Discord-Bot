# Devilman (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Devilman)

enemy = {
    "name": "Devilman",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Devilman",
    "caption": "Jackpot!",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
    ],
    "location": "Dungeon - A Challenger in the Dark",
    "enemy_type": "?",
    "hp": {
        "solo": "166",
        "duo": "282",
        "trio": "398",
        "quad": "515",
        "squad": "630",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "37%",
    "crit_damage": "137%",
    "energy_gain": "37%",
    "drops": ["Defiant Soul", "Gold: ?", "XP: ?"],
    "passives": [
        {
            "name": "SSStyle",
            "description": "Landing crits increases SSStyle. Gain 1% crit damage and 2% crit chance per stack. Killing enemies grants 1 energy and 5 SSStyle.",
        },
    ],
    "moves": [
        {
            "name": "Combo",
            "damage": "3.3 * 6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Wide Open",
            "damage": "9.8 * 2",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "3",
            "effects": "Vulnerable (2)\nCrippled (2)",
        },
        {
            "name": "Rainstorm",
            "damage": "3 * 10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "effects": "Undodgeable\nUnblockable",
        },
        {
            "name": "Jackpot!",
            "damage": "3.7 * 10",
            "type": "True",
            "target": "All Enemies",
            "energy": "5",
            "cooldown": "?",
        },
    ],
}
