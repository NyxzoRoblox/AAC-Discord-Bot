# Devilman (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Devilman)

enemy = {
    "enemy_type": "?",
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "energy_gain": "37%",
    "crit_chance": "37%",
    "crit_damage": "137%",
    "drops": ["Defiant Soul", "Gold: ?", "XP: ?"],
    "location": "Dungeon - A Challenger in the Dark",
    "name": "Devilman",
    "caption": "Jackpot!",
    "page": "Devilman",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Devilman",
    "hp": {
        "solo": "166",
        "duo": "282",
        "trio": "398",
        "quad": "515",
        "squad": "630",
    },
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
    "passives": [
        {
            "name": "SSStyle",
            "description": "Landing crits increases SSStyle. Gain 1% crit damage and 2% crit chance per stack. Killing enemies grants 1 energy and 5 SSStyle.",
        },
    ],
    "roles": [
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
            "source_page": "NPCs",
            "overview": "Found in the A Challenger in the Dark encounter. Start combat dialogue by picking the \"Prepare for battle\" dialogue option.",
        },
    ],
}
