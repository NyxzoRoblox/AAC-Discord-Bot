# Every status effect file in data/statuses.
# To add one: make its file in data/statuses, then add it to both lists below.

from data.statuses import (
    banefire,
    bleed,
    poison,
)

status_list = [
    banefire.status,
    bleed.status,
    poison.status,
]
