# A Dwarven Artifact (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Artifact)

encounter = {
    "name": "A Dwarven Artifact",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Artifact",
    "description": "As you stumble through the mines you come across an ancient chamber. What will you do?",
    "choices": [
        {
            "text": "Pay the room no mind.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Approach the artifact.",
            "outcome": "Upon entering the room, you spot some sort of artifact centered within. You hear a swirling noise eminating from the inside of the sealed object. It seems there may be a liquid contained inside, one of magical origin. Emanating from the container is an almost bitter smell.",
            "choices": [
                {
                    "text": "Sip from the bitter cup.",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = 5% + (CON Stat * 1%) Minimum: 0 CON丨Guaranteed: 95 CON",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "You close your eyes and ready yourself to down the concoction, guzzling it down in one go. For a moment, your stomach rumbles and your head hurts, but after that, you find yourself overtaken by a sudden sense of clarity. Gain: 10+ Stat Points to your highest stat -5 Stat Points to your lowest stat.",
                            "choices": [
                                {
                                    "text": "Continue on your journey",
                                    "outcome": "Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "You prepare yourself to sip from the cup, but as you do, something is off. Immedietly your stomach twists and turns, you drop the artifact before you can finish the drink within. Poison 10 -5 to a random stat.",
                            "choices": [
                                {
                                    "text": "Continue on your journey feeling ill.",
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
