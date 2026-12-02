# A Peculiar Camp (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Peculiar_Camp)

encounter = {
    "name": "A Peculiar Camp",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Peculiar_Camp",
    "description": "You encounter a strange camp, it's riddled with goblins scurrying about from place to place, their hulking chieftain approaches you with club in hand. What do you do?",
    "choices": [
        {
            "text": "Attempt to speak with the Goblin Chief",
            "outcome": "The chief peers down at you with a puzzled look on his face. \"Have you come seeking a challenge?\" He says, tilting his head.",
            "choices": [
                {
                    "text": "Nope we were just passing through!",
                    "outcome": "\"Humans do not just pass through my camp without paying the toll!\" The Goblin chief shouts, as multiple goblin toll collectors emerge from seemingly nowhere. \"67 gold... NOW!\" What do you do?",
                    "choices": [
                        {
                            "text": "Fork over your hard earned gold...",
                            "outcome": "You calmy hand over enough gold to sate the Chief's greed. And in turn are free to leave. -67 Gold",
                            "choices": [
                                {
                                    "text": "Continue on your journey.",
                                    "outcome": "Encounter ends.",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Try and reason with the Goblin Chief",
                            "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = 5% + (CHA Stat * 2.5%) Minimum: 0 CHA丨Guaranteed: 38 CHA Choose a player to appeal to the chief (CHA).",
                            "choices": [
                                {
                                    "text": "If Skill Check = Success",
                                    "outcome": "Transition to Succeed Cha Check",
                                    "choices": [],
                                },
                                {
                                    "text": "If Skill Check = Fail",
                                    "outcome": "Transition to Fail Cha Check",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Cast a charm spell on the Goblin Chief (Mage)",
                            "outcome": "Transition to Charm Goblin Chief (Mage Only)",
                            "choices": [],
                        },
                        {
                            "text": "Attack the Chief in defense of your money, or lack thereof",
                            "outcome": "Initiate Combat: Goblin Chief and Goblin",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Attack the chief in self defense",
                    "outcome": "Initiate Combat: Goblin Chief and Goblin",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Fight the Goblin Chief",
            "outcome": "Initiate Combat: Goblin Chief and Goblin",
            "choices": [],
        },
    ],
}
