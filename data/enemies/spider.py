# Spider (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Spider)

enemy = {
    "name": "Spider",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Spider",
    "caption": "Average Australian Spider",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "The Forest - Normal Encounters",
    "enemy_type": "Insect, Small",
    "hp": {
        "solo": "16-18",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "3-4",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": [
        "Spider Silk",
        "Spider Eye",
        "Spell Scroll: Consuming Web",
        "Spell Scroll: Summon Spider",
        "Gold: 14-16",
        "XP: 13-17",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Spider Bite",
            "damage": "4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison - 1",
        },
        {
            "name": "Web Attach",
            "damage": "3.5*2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Poison - 1*2",
        },
    ],
}
