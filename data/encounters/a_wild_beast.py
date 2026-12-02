# A Wild Beast (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Wild_Beast)

encounter = {
    "name": "A Wild Beast",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Wild_Beast",
    "description": "You spot a man with a strange beast like aura. He stands alone amongst a pile of corpses. What will you do?",
    "choices": [
        {
            "text": "Approach the beast",
            "outcome": "\"So you think it safe to approach me?\" The man says, turning to face you. \"Perhaps you too have a beast inside you... I can help you nurture it...\"",
            "choices": [
                {
                    "text": "Hear him out",
                    "outcome": "\"So you'll listen then? Fine, but there will be no going back. I'll teach you how to let the beast out...\"",
                    "choices": [
                        {
                            "text": "Let the beast out... (Brawler → Beast)",
                            "outcome": "Unlocks Beast subclass. (Requires Brawler) Encounter ends.",
                            "choices": [],
                        },
                        {
                            "text": "Umm... On second thought... No...",
                            "outcome": "-5% Aggro Encounter ends.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Reject the offer and flee",
                    "outcome": "\"Then get out of my sight, before I rip you to shreds for disrespecting your inner animal...\" The man says, disappointment filling the room.",
                    "choices": [
                        {
                            "text": "Continue on your journey",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                        {
                            "text": "Muster your courage and challenge the beast.",
                            "outcome": "Initiate Combat: The Beast",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Face off against the beast",
                    "outcome": "\"You chose this. Don't try to run away now... not that you'd make it very far.\"",
                    "choices": [
                        {
                            "text": "Prepare to fight",
                            "outcome": "Initiate Combat: The Beast",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Run in fear from his aura",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
