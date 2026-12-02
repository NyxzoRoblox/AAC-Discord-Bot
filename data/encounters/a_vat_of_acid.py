# A Vat of Acid (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Vat_of_Acid)

encounter = {
    "name": "A Vat of Acid",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Vat_of_Acid",
    "description": "In a random section of the sewer a vagrant sits next to a vat of acid, what will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "Encounter ends.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "\"Heh, so, you find yourself called to the goop? Then take the plunge and join me, maybe something will happen too!\" The man says with a smirk.",
            "choices": [
                {
                    "text": "Take a plunge in the goop [???]",
                    "outcome": "Unlocks the Evolved subclass (Requires Brawler). Grants 1–3 random effects from the pool below. Possible Effects: Lose 5 max HP Lose 2% Crit Chance Lose 3% Crit Damage Gain 3 Poison for the next fight Gain 3 Fractured for the next fight Gain 3 Toxin X for the next fight Gain +2% Dodge Chance Gain +10% Aggro Gain +5% Poison Resistance Gain +2 Stat Points Gain 4 Genetic Instability Gain 1 A Lion's Share of Spare Change Your hair turns green Heal 35% HP",
                    "choices": [],
                },
                {
                    "text": "I'd rather not.",
                    "outcome": "Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Assault him.",
            "outcome": "The man yawns obnoxiously as he begins to radiate pure energy. \"Psh, as if someone of such a low power level could best me. Fine, let’s see you try, but I warn you, I'm on a different level. Our powers are just merely, not even similar. You see, for as the gods have blessed me with this pool of acid, granting me powers beyond your simple mortal comprehension. I dare you, to even STEP to me, when I clearly have the favor of the world, and you...\"",
            "choices": [
                {
                    "text": "Let him finish...",
                    "outcome": "\"...are just a simple ant that would be obliterated without a moments notice, to face you would be as if I was to face nothing more than a fledgling, you stand no chance. This would not be a battle, frankly it would be a slaughter, in the blink of an eye you would be obliterated. It would merely take me throwing a simple punch for you to be blown into smithereens. Heh, it seems I've rambled long enough to accumulate a mere fraction of this acid's power which is enough to defeat the likes of you. So, brace yourselves for utter annihilation!\"",
                    "choices": [
                        {
                            "text": "A fight's inevitable.",
                            "outcome": "Initiate Combat: Super Vagrant.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Attack him while he is monologuing.",
                    "outcome": "Initiate Combat: Super Vagrant.",
                    "choices": [],
                },
                {
                    "text": "Flee while you still have the CHANCE!",
                    "outcome": "\"YEAH YOU BETTER RUN!\" can be heard as you bolt in the opposite direction.",
                    "choices": [
                        {
                            "text": "Continue on your journey.",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
