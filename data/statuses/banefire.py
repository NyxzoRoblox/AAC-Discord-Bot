# Banefire (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Status_Effects#Banefire)

status = {
    "name": "Banefire",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Status_Effects#Banefire",
    "kind": "Negative",
    "effect": "Banefire deals \"maxHP * 0.015 + 1 + X\" Necrotic Damage. Inflicts Poison on tick. Cannot be cleansed. This status counts as a burn dot, the voidscorched boon can turn it into voidblaze, however this does not interact with scorched or seared soul.",
    "inflicted_by": ["Enemies", "Players"],
    "how_it_lasts": ["Loses 1 stack at the start of each turn"],
    "damage_types": ["Poison", "Necrotic"],
    "categories": ["Damage over Time", "Applies a DoT"],
    "stacks": "X = number of stacks: more stacks, more damage",
}
