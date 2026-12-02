# Ferrum Edge (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#FerrumEdge)

equipment = {
    "name": "Ferrum Edge",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#FerrumEdge",
    "categories": ["Bloodcraft"],
    "sell_price": "0 Gold",
    "stats": ["7 INT", "7 CHA", "7 LCK", "1.07x total LCK"],
    "obtaining": ["1x Ferrum Mold"],
    "abilities": [
        {
            "name": "Corpse Collector",
            "stats": [
                "Energy: 2 | Cooldown: 5 | Type: Physical",
                "Damage: 8x2 | LCK 0.0125 CHA 0.0075 INT 0.0075",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["Deals 20% more Crit Damage", "10% Lifesteal", "1 Bleed"],
        },
        {
            "name": "Iron Moon's Wake",
            "stats": [
                "Energy: 4 | Cooldown: 6 | AoE | Type: Dark",
                "Damage: 5x3 | LCK 0.0125 CHA 0.01 INT 0.0075",
                "Undodgeable/Blockable/Missable",
            ],
            "effects": ["Gains 0.25 base damage per Bleed stack", "1 Bleed", "10% Precision"],
        },
        {
            "name": "Bloodtinge",
            "stats": ["Energy: 0 | Cooldown: 4 | Self Buff"],
            "effects": ["Takes 10% of player's current HP", "4 Keen to yourself", "3 Bleed to yourself"],
        },
    ],
    "passives": [
        {
            "name": "Bloodcraft",
            "effect": "Strike now scales with 2% CHA, 1% STR, 1% DEX, and 1% LCK. Strike deals Dark damage and has 5% Lifesteal.",
        },
        {
            "name": "Slumbering Blade",
            "effect": "Start combat with 1 Slumbering Blade stack. Gain 1 stack per turn and 2 whenever Bleed damage occurs. Upon starting a turn with 12 stacks, gain Awakened Blade for the rest of combat.",
        },
    ],
}
