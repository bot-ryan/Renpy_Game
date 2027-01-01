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
#
# Lock a choice until the player has enough points:
#   menu:
#       "Win the race" (fitness=5):           needs 5 Fitness
#       "Win the quiz" (logic=3, charisma=2): needs both
#   The player still sees a locked choice, but can't click it.
#   Always leave at least one choice in the menu unlocked, or the player gets stuck.

init python:
    STATS = {
        "logic":      {"name": "Logic",      "icon": None},
        "knowledge":  {"name": "Knowledge",  "icon": "images/ui/icons/science_icon.png"},
        "creativity": {"name": "Creativity", "icon": "images/ui/icons/art_icon.png"},
        "charisma":   {"name": "Charisma",   "icon": "images/ui/icons/influencer_icon.png"},
        "fitness":    {"name": "Fitness",    "icon": "images/ui/icons/sports_icon.png"},
    }

    # The stat each passion starts with, and how many points. The passions are in variables.rpy.
    # Saves from before influencer was added may have no passion. They start with 0 in everything.
    PASSION_BONUS = {
        "likes_science": ("knowledge", 3),
        "likes_art":     ("creativity", 3),
        "likes_games":   ("logic", 3),
        "likes_sports":  ("fitness", 3),
        "likes_influencing": ("charisma", 3),
    }

    def stat_name(stat):
        return STATS[stat]["name"]

    # The stat the player's passion gives a head start in, or None
    def passion_stat():
        for passion, (stat, points) in PASSION_BONUS.items():
            if getattr(store, passion):
                return stat
        return None

    def passion_points(stat):
        return sum(points for passion, (s, points) in PASSION_BONUS.items() if s == stat and getattr(store, passion))

    # A stat's total: the head start from the player's passion, plus the points earned in the story
    def get_stat(stat):
        return passion_points(stat) + store.player_stats.get(stat, 0)

    def add_stat(stat, amount=1):
        store.player_stats[stat] = store.player_stats.get(stat, 0) + amount
        notify_event(f"{amount:+d} {stat_name(stat)}", icon=STATS[stat]["icon"])

    # The stat with the most points (the first one in the list wins a tie)
    def best_stat():
        return max(STATS, key=get_stat)

    # All the stats in one line, such as "Logic 3, Knowledge 2"
    def stat_summary():
        return ", ".join(f"{stat_name(stat)} {get_stat(stat)}" for stat in STATS)

    # For the choice screen (in screens.rpy). "needs" looks like {"fitness": 5}.
    def choice_unlocked(needs):
        return all(get_stat(stat) >= points for stat, points in needs.items())

    def choice_text(caption, needs):
        if not needs:
            return caption
        wanted = ", ".join(f"{stat_name(stat)} {points}" for stat, points in needs.items())
        if choice_unlocked(needs):
            return f"{caption}\n{{size=-8}}{wanted}{{/size}}"
        owned = ", ".join(str(get_stat(stat)) for stat in needs)
        return f"{caption}\n{{size=-8}}Locked: needs {wanted} (you have {owned}){{/size}}"

# The points the player has earned in the story. Stored in save files.
# Use get_stat() to read a stat, because it also counts the head start from their passion.
default player_stats = {}
