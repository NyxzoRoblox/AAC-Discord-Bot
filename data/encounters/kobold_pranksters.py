# Kobold Pranksters (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Kobold_Pranksters)

encounter = {
    "name": "Kobold Pranksters",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Kobold_Pranksters",
    "description": "As you walk the rows, you spy a group of Kobold's circling a lively home, each equipped with a carton of eggs. They gear themselves to begin pelting the home but none seems to want to go first.",
    "choices": [
        {
            "text": "Approach the group",
            "outcome": "As you approach, one of the Kobolds shimmies up to you, gleefully pushing a carton into your hand. \"Wanna join us? It's fun heh heh, promise...\"",
            "choices": [
                {
                    "text": "I could throw a few I guess (STR)",
                    "outcome": "Choose a player to huck the eggs (STR)",
                    "choices": [
                        {
                            "text": "Success",
                            "outcome": "One by one, you throw and throw and throw. Pelting the home in a barrage of yolk and egg whites as the Kobolds look on with complete admiration for your bold trickery.",
                            "choices": [
                                {
                                    "text": "Did I do it right?",
                                    "outcome": "As you finish your carton the Kobolds urge you to scurry off with them before anybody notices. \"Dude. That was SICK! You might be the best prankster in town with that arm! Here, take some of our candy, you earned it for egging the craziest old man on the block!\" The Kobolds shout as they shower you with candy. Reward: Random Candies",
                                    "choices": [
                                        {
                                            "text": "Take your candy and leave",
                                            "outcome": "The encounter ends.",
                                            "choices": [],
                                        },
                                    ],
                                },
                            ],
                        },
                        {
                            "text": "Failure",
                            "outcome": "You prepare yourself, and throw your first egg! But, your aim is off, just a bit low maybe you think as the egg flies through a slightly ajar window...",
                            "choices": [
                                {
                                    "text": "Did I do that?",
                                    "outcome": "As the question escapes your lips, you look around to find all the Kobolds are already fleeing. \"WHO THREW THAT!\" A familiar voice shrieks in anger.",
                                    "choices": [
                                        {
                                            "text": "Gulp",
                                            "outcome": "In an instant the front door flings open, a strange figure emerging from within. \"YOU AGAIN?!?!?!\" despite the mask, the undead is clearly upset. \"LAST TIME, CAULDRO HAD TO STITCH ME BACK TOGETHER FOR 7 STRAIGHT HOURS, AND NOW YOU'RE EGGING MY HOUSE!?!?!?!\" The rerisen Grandpa screams as he charges toward you.",
                                            "choices": [
                                                {
                                                    "text": "Face the Grandpa",
                                                    "outcome": "Initiate Combat: Grandpa, Rerisen, Candied Rat, Halloween Spirit, Candy Creeper, Cauldling",
                                                    "choices": [],
                                                },
                                            ],
                                        },
                                    ],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Attack the pranksters for their candy",
                    "outcome": "Initiate Combat: Kobold Prankster",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Attack the pranksters for their candy",
            "outcome": "Initiate Combat: Kobold Prankster",
            "choices": [],
        },
        {
            "text": "Pay the tricksters no mind",
            "outcome": "You exit the scene without issue.",
            "choices": [
                {
                    "text": "Continue on your journey",
                    "outcome": "The encounter ends.",
                    "choices": [],
                },
            ],
        },
    ],
}
