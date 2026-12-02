# Cult Ritual (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Cult_Ritual)

encounter = {
    "name": "Cult Ritual",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Cult_Ritual",
    "description": "You spot a strange arrangement of two candles up against a wall. They're lit, so it means that there must be someone nearby, though you can't see anyone.",
    "choices": [
        {
            "text": "Walk closer to inspect the candles",
            "outcome": "As you approach the candles, you stumble forwards into the wall, revealing a false wall. The entrance into whatever was behind it is obscured by some sort of magical barrier. It's pitch black, yet a red light seeps through. You are able to put your hand through, however.",
            "choices": [
                {
                    "text": "Cautiously head through the barrier",
                    "outcome": "The sight you are met with almost immediately upon entering this barrier is, truly bizzare. Some sort of secret evil ritual is currently being held here, and it looks like its almost finished!",
                    "choices": [
                        {
                            "text": "Hurry and try to stop the ritual",
                            "outcome": "You quickly run up and kick one of the candles out, immediately stopping the ritual. The ominous light begins to fade, and everything goes back to normal. It looks like everything is alright now, and you notice the man unconcious in the middle looks familiar. \"YOU! WHO ARE YOU!\" The cultist exclaims angrily. He and his followers seem to be extraordinarily furious at you. \"DO YOU REALLY THINK YOU'll ESCAPE FROM HERE AFTER WHAT YOU'VE DONE? I'LL SACRIFICE YOU TO MY LORD!\"",
                            "choices": [
                                {
                                    "text": "Oh no you wont!",
                                    "outcome": "Initiate Combat: Follower and Rat Cultist",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Rush to aid the ritual",
                            "outcome": "\"YES! YES! YES!\" The cultist exclaims with joy as you provide your power to the ritual. \"THIS IS IT! I CAN FEEL IT! TRUE CHAOTIC ENERGY!\" The cultist seems elated as the ritual comes to a close. \"WAIT.... WHO... ARE... YOU!\" The cultist exclaims angrily as he and his followers seem to be extraordinarily furious at you. But before the cutlist can act against you, a dark power begins to rise. Reality as you know it seems to distort as soon as the man stands up. \"Hmm.. Pathetic. These fools couldn't properly ressurect me. No matter, this should be more than enough power for now.\" He chuckles to himself.",
                            "choices": [
                                {
                                    "text": "I'll handle this...",
                                    "outcome": "Initiate Combat: Visage of the Operator, Shard of Miiter",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Run away immediately",
                            "outcome": "You walk away and leave the encounter.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Pass up on this discovery and head elsewhere",
                    "outcome": "You walk away and leave the encounter.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Avoid the suspicious arrangement",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
