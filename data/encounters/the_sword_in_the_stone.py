# The Sword in The Stone (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Sword_in_the_Stone)

encounter = {
    "name": "The Sword in The Stone",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Sword_in_the_Stone",
    "description": "You find yourself facing a clearing in the woods. There a sword sits plunged into a large stone. What do you do?",
    "choices": [
        {
            "text": "Walk away from the clearing.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the sword.",
            "outcome": "The blade sits idly, almost begging to be drawn from the stone",
            "choices": [
                {
                    "text": "Try to draw the blade",
                    "outcome": "Gain 1 Stat Point.",
                    "choices": [],
                },
                {
                    "text": "Pull as hard as you can",
                    "outcome": "Gain 1 Stat Point, 2 if Rampager. 10% chance to get the Sword In Stone(Rampager only)",
                    "choices": [],
                },
                {
                    "text": "Give it a nice little tug",
                    "outcome": "Gain 1 Stat Point, 2 if Warrior, Rampager, or JOAT. 5% chance to get the Linked Sword(Warrior/Rampager/Grudge Settler/JOAT only)",
                    "choices": [],
                },
            ],
        },
    ],
}
