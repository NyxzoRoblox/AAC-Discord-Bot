# A Dwarven Slayer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Slayer)

encounter = {
    "name": "A Dwarven Slayer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Slayer",
    "description": "You notice a dwarf sitting alone in the mines amongst a pile of goblins. He appears preoccupied as he writes into an old looking book. what will you do?",
    "choices": [
        {
            "text": "Leave him be.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the dwarf.",
            "outcome": "As you approach the dwarf perks up for a moment, glaring at you before dropping the intimidating stare in favor of a hardy smile. \"BAHAHA! Well you guys are lucky, you're not in here. But, you curious then? Wanna know what they did?\" The dwarf says absent mindedly flipping through his book.",
            "choices": [
                {
                    "text": "Reject the offer.",
                    "outcome": "Encounter ends",
                    "choices": [],
                },
                {
                    "text": "Ready your weapons against the dwarf.",
                    "outcome": "Initiate Combat: Slayer Captain Thorgrim Ironhammer",
                    "choices": [],
                },
                {
                    "text": "Couldn't have been that BAD.",
                    "outcome": "\"I knew you were the curious type, lets see here... defiling dwarven territories with the intent of invasion. So speaks the book of grudges laddie, and so my hammer was swiftly chosen to be their judge.” The dwarf speaks with an almost fulfilled tone, he seems honored to have slain these goblins.",
                    "choices": [
                        {
                            "text": "Learn from the dwarf",
                            "outcome": "Unlocks the Grudge Settler subclass(Requires Warrior)",
                            "choices": [],
                        },
                        {
                            "text": "Reject the offer",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
