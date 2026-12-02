# Goldhand's Blade (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#GoldhandsBlade)

equipment = {
    "name": "Goldhand's Blade",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#GoldhandsBlade",
    "categories": ["Swords"],
    "sell_price": "25 Gold",
    "stats": ["10 DEX", "10% Crit Chance"],
    "obtaining": [
        "Face the Elves (Elven Camp)",
        "Be Dwarf and choose \"On me mother's uncle's brother's beard I shall not!\" for this option to appear.",
    ],
    "abilities": [],
    "passives": [
        {
            "name": "Elvish Footwork",
            "effect": "Abilities that scale with STR but not DEX gain DEX scaling equal to their STR scaling, then have their STR scaling halved. Abilities that scale with both STR and DEX, where STR scaling is higher, have their STR and DEX scaling values swapped, then gain a 10% boost to the new DEX scaling. If both STR and DEX scalings are equal, also gain a 10% boost to DEX scaling.",
        },
    ],
}
