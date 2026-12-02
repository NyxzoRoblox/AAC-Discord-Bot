# Carnival (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Carnival)

encounter = {
    "name": "Carnival",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Carnival",
    "description": "You spot a caged man being held before a carnival of clowns. They giggle and dance around the clearly downtrodden man. What will you do?",
    "choices": [
        {
            "text": "Approach the carnival",
            "outcome": "\"Ho ho! We have come to bring true happiness and fruitful laughter to the dungeon, ho ho!\" the clowns say, jumping around with childlike glee. \"For our first act... Uhhhh... You're gonna flip this coin, and if it lands on tails, this man shall perish!\"",
            "choices": [
                {
                    "text": "This is quite funny, agree to flip the coin",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = 25% + (LCK Stat * 0.75%) Minimum: 0 LCK丨Guaranteed: 100 LCK Choose a player to flip the coin (LCK).",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "The coin seems to fall forever before finally landing on heads. It felt heavy on one side. \"Hmph, well... I guess he gets to go free. Enjoy your newfound lease on life! That sure was hilarious, human! You were a great stage hand! Here, for your efforts take this!\" The clowns say, placing something in your hands as they begin letting the caged man go.",
                            "choices": [
                                {
                                    "text": "Take their gift and thank them",
                                    "outcome": "You take their gift as the caged man scurries off after shouting \"thank you\" about twenty times. In an instant, the clowns seemingly disappear along with their tent. 1x Balloon Mallet Polka Dot Top Unlock the I Like Those Odds! achievement Encounter ends.",
                                    "choices": [],
                                },
                                {
                                    "text": "Attack the clowns while they aren't looking",
                                    "outcome": "Initiate Combat: Clown, Clown, Clown",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "The coin seems to fall forever before finally landing on tails. It felt heavy on one side. \"Hmph, oh well! Time to bye bye! That sure was hilarious, human! You were a great stage hand! But now we need a new prisoner...\" The clowns start looking at you. \"Hey... since you did such a great job, how about you get in this cage.\"",
                            "choices": [
                                {
                                    "text": "Sure, why not?",
                                    "outcome": "The clowns grab you and lock you in the cage as they wait patiently for someone else to come. After a while, they get bored and decide to leave. Time passes, but they never return. After a few hours of struggling and gnawing at the surprisingly sturdy bars, you manage to break out—but not without various injuries. -15 HP 2 Exhaustion Stacks Encounter ends.",
                                    "choices": [],
                                },
                                {
                                    "text": "What? No!",
                                    "outcome": "Initiate Combat: Clown, Clown, Clown",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "What? Don't let this happen",
                    "outcome": "\"Hey, what are you doing! This is no fun! Stop misbehaving or you will have to perish instead!\"",
                    "choices": [
                        {
                            "text": "Fight the clowns",
                            "outcome": "Initiate Combat: Clown, Clown, Clown",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Move on from the scene",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
