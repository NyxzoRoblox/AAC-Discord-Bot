# Unraveling (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Status_Effects#Unraveling)

status = {
    "name": "Unraveling",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Status_Effects#Unraveling",
    "kind": "Negative",
    "effect": "Unraveling deals \"2 + (x * 0.3) * 1.2 ^ (x - 1)\" True Damage. X represents unravelingTurns, the number of turns the target has been afflicted with Unraveling. Unraveling damage cannot be reduced below its base value and cannot be cleansed.",
    "inflicted_by": ["Enemies", "Players"],
    "how_it_lasts": ["Loses 1 stack at the start of each turn"],
    "damage_types": ["True"],
    "categories": ["Damage over Time"],
    "stacks": "X = number of stacks: more stacks, more damage",
}
