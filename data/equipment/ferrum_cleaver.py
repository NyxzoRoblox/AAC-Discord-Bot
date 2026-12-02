# Ferrum Cleaver (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#FerrumCleaver)

equipment = {
    "name": "Ferrum Cleaver",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#FerrumCleaver",
    "categories": ["Bloodcraft"],
    "sell_price": "0 Gold",
    "stats": ["7 STR", "7 INT", "7 CHA", "1.07x total STR"],
    "obtaining": ["1x Ferrum Mold"],
    "abilities": [
        {
            "name": "Crimson Split",
            "stats": [
                "Energy: 2 | Cooldown: 4 | Type: Dark",
                "Damage: 12 | STR 0.02 CHA 0.015 INT 0.01",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["Gains 0.5 Base Damage per Bleed stack", "3 Bleed", "2 Vulnerable", "2 Hemorrhage"],
        },
        {
            "name": "Blood Warden",
            "stats": ["Energy: 1 | Cooldown: 5 | Self Buff", "Heal: 8 | MaxHP 0.05"],
            "effects": ["4 Blood Warden", "3 Bleed to yourself"],
        },
    ],
    "passives": [
        {
            "name": "Bloodcraft",
            "effect": "Strike now scales with 2% CHA, 1% STR, 1% DEX, and 1% LCK. Strike deals Dark damage and has 5% Lifesteal.",
        },
        {
            "name": "Bastion of Blood",
            "effect": "CHA increases aggro instead of decreasing it.",
        },
        {
            "name": "Devour The Weak",
            "effect": "Attacks against Fractured targets have 25% Lifesteal.",
        },
    ],
}
