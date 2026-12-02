# Ancient Elven Blade (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#AncientElvenBlade)

equipment = {
    "name": "Ancient Elven Blade",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#AncientElvenBlade",
    "categories": ["Swords"],
    "sell_price": "100 Gold",
    "stats": ["14 DEX", "10 INT"],
    "obtaining": [
        "True Elven Hero (Mines Final Boss)",
        "Unwrapping the Wrapped Ancient Elven Blade from Destined Path: Hero of Elfkin fully by Defeating the Mines and using The Chosen One.",
        "True Elven Hero: Path A (Sewer Final Boss)",
        "Unwrapping the Wrapped Ancient Elven Blade from Destined Path: Hero of Elfkin fully by Defeating the Sewer and using The Chosen One.",
        "True Elven Hero: Path B (Sewer Final Boss)",
        "Unwrapping the Wrapped Ancient Elven Blade from Destined Path: Hero of Elfkin fully by Defeating the Mines and Sewer.",
    ],
    "abilities": [
        {
            "name": "Ancient Spear",
            "stats": [
                "Energy: 3 | Cooldown: 5 | AoE | Type: Dark",
                "Damage: 3.5x3 | DEX 0.0125 INT 0.0125",
                "Undodgeable/Blockable/Unmissable",
            ],
            "effects": ["1 Bleed", "1 Soulrend", "15% Precision"],
        },
    ],
    "passives": [
        {
            "name": "Elvish Footwork",
            "effect": "Abilities that scale with STR but not DEX gain DEX scaling equal to their STR scaling, then have their STR scaling halved. Abilities that scale with both STR and DEX, where STR scaling is higher, have their STR and DEX scaling values swapped, then gain a 10% boost to the new DEX scaling. If both STR and DEX scalings are equal, also gain a 10% boost to DEX scaling.",
        },
    ],
}
