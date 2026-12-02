# Deadend Saloon (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Deadend_Saloon)

encounter = {
    "name": "Deadend Saloon",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Deadend_Saloon",
    "description": "As you trudge through the dungeon, you notice the terrain shifts to a deserty environment, housing a saloon within.",
    "choices": [
        {
            "text": "Approach the saloon",
            "outcome": "The saloon sits quietly as you approach, on the wall a single bounty poster indicates that anybody was ever here. \"Wanted, Two Gun Thomas' it reads. You feel a dangerous aura coming from it...",
            "choices": [
                {
                    "text": "Grab the ominous poster",
                    "outcome": "As you grab the poster, you feel an encroaching darkness rush over you as three individuals rise from the dungeon floor, guns ready, ready for a fight.",
                    "choices": [
                        {
                            "text": "A fight's inevitable",
                            "outcome": "Initiate Combat: Two Gun Thomas, Undead Shotgunner and Undead Rifle Man",
                            "choices": [],
                        },
                        {
                            "text": "Ask for a duel, the old fashioned way. (Drifter)",
                            "outcome": "You challenge the undead to an old fashioned duel. They look at each other for a moment before the man with a hat speaks up. \"Well well well... Even after death I, Two Gun Thomas, can never refuse a duel. The terms will be simple. I will duel one of you in an old fashioned gun duel. If I win, I'll take a portion of your souls, and if you win, you can have mine. Do you accept?\"",
                            "choices": [
                                {
                                    "text": "Let's just jump them",
                                    "outcome": "Initiate Combat: Two Gun Thomas, Undead Shotgunner and Undead Rifle Man",
                                    "choices": [],
                                },
                                {
                                    "text": "Agree to the duel",
                                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -100% + (DEX Stat * 1.5%) Minimum: 67 DEX丨Guaranteed: 134 DEX Choose a player to duel Two Gun Thomas (DEX)",
                                    "choices": [
                                        {
                                            "text": "If Skill Check = Success",
                                            "outcome": "You accept the gunslinger's challenge. dust settles and the world goes quiet, your chosen duelist steps forward steady, focused. Two Gun Thomas tips his hat, his hollow eyes gleaming. A heartbeat passes... then the crack of gunfire splits the silence. When the smoke clears, the first thing you see is a hat fall on the ground. Thomas's revolver's slip from his grasp as his body and the other undead disappate into dust. Victory is yours. Get: Ghastly Denim(Stash) Shadowy Hat(Stash) Wraith's Promise 100 Gold 50 EXP Encounter ends",
                                            "choices": [],
                                        },
                                        {
                                            "text": "If Skill Check = Fail",
                                            "outcome": "You accept the duel, and your duelist steps forward. Two Gun Thomas gives a slow grin, his fingers twitching near his holster. The air grows tense-then the shot rings out. When the dust settles, it's your ally who falls. Thomas spins his revolver once before holstering it. \"Honor upheld, he says, as a cold dread seeps through your party. You feel something cold escape from your chest... -10 to ALL STATS(Whole party) Encounter ends",
                                            "choices": [],
                                        },
                                    ],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Leave the creepy poster",
                    "outcome": "You walk away and leave the encounter.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Move on from the scene",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
