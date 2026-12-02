# Wizard Tower (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Wizard_Tower)

encounter = {
    "name": "Wizard Tower",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Wizard_Tower",
    "description": "You spot a wizard sat outside his tower. What will you do?",
    "choices": [
        {
            "text": "Approach the wizard",
            "outcome": "\"Well met travelers!\". The wizard says with a loud shout. \"Have you come in search of goods to help you on your noble quest?! Come I have many to give\".",
            "choices": [
                {
                    "text": "I'd love some magical goods",
                    "outcome": "\"Ah perfect let me just search my box of endless magical goodies! And fetch you something...\". The wizard says searching for a while before producing an item for you and waving you off. Get an item from the pool above Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Try and sneak around the old man and rob him",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -10% + (DEX Stat * 3%) Minimum: 4 DEX丨Guaranteed: 37 DEX Choose a player to do the sneaking (DEX)",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "You sneak around the old man as he scratches his head wondering if you found him boring. As he frantically searches for you, you find yourself face to face with his stash. Get an item from the pool above Encounter ends",
                            "choices": [],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "You make your way into his tower as he searches for you. But as you begin to rifle through his stash, you are spotted by the old man! He charges you staff in hand. Proclaiming he won't let you steal from him! Initiate Combat: Angered Wizard and Pebble/Bee/Spider",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "No thank you",
                    "outcome": "\"Oh... Well thats ok, thank you for stopping by anyways even if I couldn't help!\" The wizard says trying to keep a brave face, although it's clear he's a big sad. Encounter ends",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Leave the wizard be",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
