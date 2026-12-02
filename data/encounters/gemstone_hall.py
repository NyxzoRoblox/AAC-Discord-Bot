# Gemstone Hall (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Gemstone_Hall)

encounter = {
    "name": "Gemstone Hall",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Gemstone_Hall",
    "description": "You find an unmined sector of the operation sporting a bright glowing jeweled rock. What will you do?",
    "choices": [
        {
            "text": "Pay the alluring gems no mind.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Approach the gem.",
            "outcome": "As you inspect the rock you spot some unused mining equipment nearby, the gem calls to you. Something is off about it, it looks like you could knock it over with a light tap but it wont budge at all.",
            "choices": [
                {
                    "text": "Attempt to mine the gem out",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -25% + (STR Stat * 2.5%) Minimum: 11 STR丨Guaranteed: 50 STR",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "As you hack away at the stone, chipping rubble from the precious jewel, something gives. In one glorious piece, the rock falls from its stone seat directly into your palm. Gain: 3 Rock Fragments 2 Gemstones 1 Budding Gemstone",
                            "choices": [],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "Swing after swing affords no progress, before finally! You take a swing and miss... Cracking the gem in one fatal blow... Energy disperses everywhere as the pieces lay still.",
                            "choices": [
                                {
                                    "text": "Continue on your journey saddened.",
                                    "outcome": "Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
