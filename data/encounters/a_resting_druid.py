# A Resting Druid (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Resting_Druid)

encounter = {
    "name": "A Resting Druid",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Resting_Druid",
    "description": "You come across a strange man, he sits among the woodland animals. What will you do?",
    "choices": [
        {
            "text": "Speak with the druid",
            "outcome": "\"Hello... What brings you to my grove?\" The man says in a calm tone",
            "choices": [
                {
                    "text": "Ask for guidance",
                    "outcome": "\"Ah, yes the teachings of my grove are open to those with an inclination for such work. Come I'll teach you what I know\" The druid says eager to begin lessons",
                    "choices": [
                        {
                            "text": "Listen to his lecture",
                            "outcome": "The man gives a lecture on how to properly utilize nature energy, at the end of his speech he asks you if you want to swear an oath to protect the forest for power",
                            "choices": [
                                {
                                    "text": "Swear the Oath",
                                    "outcome": "Unlocks the Druid subclass (Requires Priest)",
                                    "choices": [],
                                },
                                {
                                    "text": "Reject the oath, but remember his lessons on nature",
                                    "outcome": "Gain 3% Incoming Healing and 3% Outgoing Healing",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Ask to pet the animals of the grove",
                    "outcome": "\"Oh, Yeah I suppose you could pet them\".",
                    "choices": [
                        {
                            "text": "Enjoy your time petting the animals and then leave.",
                            "outcome": "MaxHP Heal",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Rush the druid and assault him!",
                    "outcome": "\"If you wish to fight me, I will not hold back! Even if I don't wish to hurt you...\" The druid says with a sad expression.",
                    "choices": [
                        {
                            "text": "Face the druid",
                            "outcome": "Initiate combat: Grovetender Kai and Paul",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Avoid the weirdo and his bear",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
