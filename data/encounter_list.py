# Every encounter file in data/encounters.
# To add one: make its file in data/encounters, then add it to both lists below.

from data.encounters import (
    a_challenger_in_the_dark,
    a_wild_beast,
    busted_caravan,
)

encounter_list = [
    a_challenger_in_the_dark.encounter,
    a_wild_beast.encounter,
    busted_caravan.encounter,
]
