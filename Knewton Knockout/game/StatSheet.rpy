# game/StatSheet.rpy

# HOW TO USE THIS SHEET
#
# Rename a stat:
#   Change its "name" below. Every line in the story updates by itself.
#   Leave the word on the left ("logic") alone, because the story files use it.
#
# Add a stat:
#   Copy one of the lines in STATS and give it a new word on the left.
#
# Give the player points in the story (this also shows the popup):
#   $ add_stat("logic", 2)        gives 2 points
#   $ add_stat("logic", -1)       takes 1 point away
#
# Use a stat in the story:
#   if get_stat("logic") >= 3:
#   "Your [stat_name('logic')] went up!"

init python:
    STATS = {
        "logic":      {"name": "Logic",      "icon": None},
        "knowledge":  {"name": "Knowledge",  "icon": "images/ui/icons/science_icon.png"},
        "creativity": {"name": "Creativity", "icon": "images/ui/icons/art_icon.png"},
        "charisma":   {"name": "Charisma",   "icon": None},
        "fitness":    {"name": "Fitness",    "icon": "images/ui/icons/sports_icon.png"},
    }

    def stat_name(stat):
        return STATS[stat]["name"]

    def get_stat(stat):
        return store.player_stats.get(stat, 0)

    def add_stat(stat, amount=1):
        store.player_stats[stat] = get_stat(stat) + amount
        notify_event(f"{amount:+d} {stat_name(stat)}", icon=STATS[stat]["icon"])

    # The stat with the most points (the first one in the list wins a tie)
    def best_stat():
        return max(STATS, key=get_stat)

    # All the stats in one line, such as "Logic 3, Knowledge 2"
    def stat_summary():
        return ", ".join(f"{stat_name(stat)} {get_stat(stat)}" for stat in STATS)

# The player's points. Stored in save files.
default player_stats = {}
