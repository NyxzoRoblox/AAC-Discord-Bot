# Crimson Forge (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Crimson_Forge)

encounter = {
    "name": "Crimson Forge",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Crimson_Forge",
    "description": "As you wander down an old hallway, the cold stone you were getting familiar with is stained crimson as you approach the sound of clanging metal.",
    "choices": [
        {
            "text": "Continue onward",
            "outcome": "As you make your way forward, eventually, you find yourself standing before a large keep within the dungeon, outside two strange figures speak. \"They must be finished, lest the master get angry...\" an annoyed looking pale skinned woman speaks.",
            "choices": [
                {
                    "text": "Approach the group",
                    "outcome": "In the blink of an eye, the two smaller figures are running at you, \"Underbloods...\" one remarks, \"Sickening...\" the other replies. \"We need nothing from your kind...\" they say in unison as their weapons move to execute.",
                    "choices": [
                        {
                            "text": "Keep your composure... (Bloodkindred Warlock)",
                            "outcome": "\"Stop.\" an unknown voice belows out only a single word, and yet its impact cascades across all who hear it like an unseen pressure. The twins who once looked like they were poised to kill, now cower in fear as an imposing man exits the keep. \"It is rare to see one of your caliber. Tell me, what do you seek to gain?\"",
                            "choices": [
                                {
                                    "text": "Power",
                                    "outcome": "(Nothing)",
                                    "choices": [
                                        {
                                            "text": "Make a pact (Bloodkin → Proletarius Ferrum)",
                                            "outcome": "Becomes the Proletarius Ferrum class advancement. (Requires Bloodkin Warlock)",
                                            "choices": [],
                                        },
                                        {
                                            "text": "Reject the offer.",
                                            "outcome": "Encounter ends",
                                            "choices": [],
                                        },
                                    ],
                                },
                                {
                                    "text": "Entertaiment",
                                    "outcome": "\"A curious soul, one whose eyes have not dulled...\"",
                                    "choices": [
                                        {
                                            "text": "Make a pact (Bloodkin → Proletarius Ferrum)",
                                            "outcome": "Becomes the Proletarius Ferrum class advancement. (Requires Bloodkin Warlock)",
                                            "choices": [],
                                        },
                                        {
                                            "text": "Reject the offer.",
                                            "outcome": "Encounter ends",
                                            "choices": [],
                                        },
                                    ],
                                },
                                {
                                    "text": "Purpose",
                                    "outcome": "\"The figure says nothing. With a flick of its sword, he launches something into your hands... It's a cube?\" 1x Fractaling Cube (Stash)",
                                    "choices": [
                                        {
                                            "text": "Make a pact (Bloodkin → Proletarius Ferrum)",
                                            "outcome": "Becomes the Proletarius Ferrum class advancement. (Requires Bloodkin Warlock)",
                                            "choices": [],
                                        },
                                        {
                                            "text": "Reject the offer.",
                                            "outcome": "Encounter ends",
                                            "choices": [],
                                        },
                                    ],
                                },
                            ],
                        },
                        {
                            "text": "Wait! (Bloodkin Warlock)",
                            "outcome": "\"Stop.\" an unknown voice belows out only a single word, and yet its impact cascades across all who hear it like an unseen pressure. The twins who once looked like they were poised to kill, now cower in fear as an imposing man exits the keep.",
                            "choices": [
                                {
                                    "text": "We have come for an audience?",
                                    "outcome": "\"Hmph\" the figure grunts as he nudges toward you. The two vampires speak for him. \"He offers you a pact, one forged in blood...\" They say in unison. \"Be happy his grace sees something worthy of anything but CRUSHI-.\" one of the vampires starts in before a sharp glance ends their to be rant.\"",
                                    "choices": [
                                        {
                                            "text": "Make a pact (Bloodkin → Proletarius Ferrum)",
                                            "outcome": "Becomes the Proletarius Ferrum class advancement. (Requires Bloodkin Warlock)",
                                            "choices": [],
                                        },
                                        {
                                            "text": "Reject the offer.",
                                            "outcome": "Encounter ends",
                                            "choices": [],
                                        },
                                    ],
                                },
                                {
                                    "text": "Attack the vampires",
                                    "outcome": "You prepare yourself for battle as the twins enter fighting stances \"These ones are lively!\" One says with a grin \"Good, I was getting hungry...\" the other confirms the plan. Initiate Combat: Aurelia and Aureliana",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Prepare to fight",
                            "outcome": "Initiate Combat: Aurelia and Aureliana",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Attack the group",
                    "outcome": "You prepare yourself for battle as the twins enter fighting stances \"These ones are lively!\" One says with a grin \"Good, I was getting hungry...\" the other confirms the plan.",
                    "choices": [
                        {
                            "text": "...",
                            "outcome": "Initiate Combat: Aurelia and Aureliana",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Leave while you can",
                    "outcome": "You walk away and leave the encounter.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Leave this place",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
