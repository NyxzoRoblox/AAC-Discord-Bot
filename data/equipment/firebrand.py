# Firebrand (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#Firebrand)

equipment = {
    "name": "Firebrand",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#Firebrand",
    "categories": ["Swords"],
    "sell_price": "25 Gold",
    "stats": ["17 STR", "12 CON", "5% Block DR"],
    "obtaining": [
        "Linked Destiny (Mines Final Boss)",
        "Defeat the Mines Final Boss with Linked Sword equipped. It will be added into your inventory after the last dialogue.",
    ],
    "abilities": [
        {
            "name": "Meteor Rain",
            "stats": [
                "Energy: 2 | Cooldown: 5 | AoE | Type: Fire",
                "Damage: 10 | STR 0.01",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["1 Scorched", "3 Burn", "10% Precision"],
        },
    ],
    "passives": [
        {
            "name": "Firebrand",
            "effect": "Applies Burn on the target on hit.",
        },
    ],
}
