# Investigate Toxic Waters (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Investigate_Toxic_Waters)

encounter = {
    "name": "Investigate Toxic Waters",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Investigate_Toxic_Waters",
    "description": "This water appears to be quite acidic, and judging by the skeletons it'll melt you. You can spot some kind of large fish swimming just fine though..",
    "choices": [
        {
            "text": "Attempt to catch the fish.",
            "outcome": "You pick up a nearby conveniently placed fishing rod, mentally prepared to catch this gargantuan fish. This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -30% + (STR Stat * 2%) Minimum: 16 STR丨Guaranteed: 65 STR",
            "choices": [
                {
                    "text": "If Skill Check = Sucess",
                    "outcome": "You cast your line expertly, and the fish falls for the bait! Your muscles bulge as you reel your fishing rod back with all your might, sending the fish airborne and landing right in front of you..",
                    "choices": [
                        {
                            "text": "Continue with your fish",
                            "outcome": "1x Radioactive Carp Encounter ends",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "If Skill Check = Failure",
                    "outcome": "You cast your line beautifully, and the fish falls for the bait! You try to reel it in, but you can't seem to muster enough strength. The fish jolts away and flings you in, splashing water on everyone else in the process..",
                    "choices": [
                        {
                            "text": "Oh Well...",
                            "outcome": "5 Toxin X Encounter ends",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Ignore the fish and look towards the water.",
            "outcome": "The fish seems a little too large to catch, maybe there's something else to do?",
            "choices": [
                {
                    "text": "Scoop some toxic water",
                    "outcome": "1x Vial of Toxic Water Encounter ends",
                    "choices": [],
                },
                {
                    "text": "Jump into the toxic sewer water?",
                    "outcome": "10 Toxin X Get the Radioactive achievement",
                    "choices": [],
                },
            ],
        },
    ],
}
