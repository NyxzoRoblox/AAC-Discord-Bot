# Twin Ferrum Harvesters (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#TwinFerrumHarvesters)

equipment = {
    "name": "Twin Ferrum Harvesters",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#TwinFerrumHarvesters",
    "categories": ["Bloodcraft"],
    "sell_price": "0 Gold",
    "stats": ["7 DEX", "7 INT", "7 CHA", "1.07x total DEX"],
    "obtaining": ["1x Ferrum Mold"],
    "abilities": [
        {
            "name": "Crimson Hook",
            "stats": [
                "Energy: 2 | Cooldown: 4 | Type: Dark",
                "Damage: 4.5x2 | DEX 0.025 CHA 0.02 INT 0.015",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["Gains 0.25 base damage per Bleed stack", "20% Lifesteal", "1 Hemorrhage", "2 Bleed"],
        },
        {
            "name": "Harvester",
            "stats": [
                "Energy: 1 | Cooldown: 3 | Type: Dark",
                "Damage: 7 | DEX 0.03 CHA 0.025 INT 0.02",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": [
                "Consumes all Bleed on the target",
                "deals 2 extra base damage per stack consumed",
                "25% Lifesteal",
            ],
        },
    ],
    "passives": [
        {
            "name": "Bloodcraft",
            "effect": "Strike now scales with 2% CHA, 1% STR, 1% DEX, and 1% LCK. Strike deals Dark damage and has 5% Lifesteal.",
        },
        {
            "name": "Hungering Alloy",
            "effect": "Whenever you Lifesteal, gain a stacking 1.5% ability damage buff and 0.5% Lifesteal buff up to 20 stacks.",
        },
    ],
}
