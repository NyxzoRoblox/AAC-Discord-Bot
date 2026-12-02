# Portal in the Dungeon (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Portal_in_the_Dungeon)

encounter = {
    "name": "Portal in the Dungeon",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Portal_in_the_Dungeon",
    "description": "You find yourselves stumbling across what appears to be a portal in the dungeon. It's clear it hasn't seen use in a long time. The room is full of scattered furniture; it appears a struggle once broke out in here. What will you do?",
    "choices": [
        {
            "text": "Approach the portal",
            "outcome": "The portal feels as if it's calling out to you. It wants something...",
            "choices": [
                {
                    "text": "Take a closer look",
                    "outcome": "Looking closer, you notice a small divot where something can be placed. It beckons you.",
                    "choices": [
                        {
                            "text": "Use the Summoning Star (Requires: Summoning Star)",
                            "outcome": "The portal ignites in a flash, humming to life and exuding a strange aura. After a moment, a piercing voice enters your head. It starts as a high shrill before conforming into a conglomerate of voices. Your head aches as a message echoes through your mind: \"Allow the void to make its mark, or be slain.\"",
                            "choices": [
                                {
                                    "text": "Open your mind to the void",
                                    "outcome": "As you stop resisting this otherworldly pressure, you feel something infiltrate itself into the very fibers of your memory... Something has happened... -20% max HP 5 Stat Points Unlocks the Such Fascinating Evolution achivement Unlocks the Voidtouched boon. Encounter ends.",
                                    "choices": [],
                                },
                                {
                                    "text": "Resist the voices",
                                    "outcome": "As you try to resist the voices, you fall to the ground, struggling. The portal erupts in a dark glow, causing the shadows beneath you to stretch, twisting into razor-sharp claws that wrap around your ankles, dragging you into the portal... Transition to Pre-fight.",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Leave the strange portal",
                            "outcome": "You feel as if you've avoided a tragedy. Encounter ends.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Leave the strange portal",
                    "outcome": "You feel as if you've avoided a tragedy. Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Move on from the scene",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
    ],
}
