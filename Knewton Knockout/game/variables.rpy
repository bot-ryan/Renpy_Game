# STORES ALL VARIABLES USED IN THE GAME

# Friendship points (from 0.0 to 1.0). Everyone's are here.
# To add someone, use their id from CharacterSheet.rpy with a capital first letter, then _friendship.
# The planner finds them by that name.

# Chapter 2
default Sibling_friendship = 0.7

# Chapter 3
default Allenna_friendship = 0.2
default Celeste_friendship = 0.2

# Chapter 4 - Math
default Owen_friendship = 0.2
default Ruby_friendship = 0.2

# Chapter 4 - Science
default Theo_friendship = 0.2
default Dev_friendship = 0.2

# Chapter 4 - Art
default Sam_friendship = 0.2

# Chapter 4 - English
default Nadia_friendship = 0.2
default Kenji_friendship = 0.2

# Chapter 4 - P.E.
default Marcus_friendship = 0.2
default Zara_friendship = 0.2

# Prologue 
default player_gender = "M"
default brother_name = "Shakey"
default sister_name = "Nana"

# Chapter 1 - Intro 
default likes_art = False
default likes_science = False
default likes_games = False
default likes_sports = False
default likes_influencing = False



init python:
    # 1. Helper functions to fetch hex colors from CHARACTER_DATA
    def get_brother_color():
        return CHARACTER_DATA.get("jake", {}).get("color", "#66b2ff")  # Default soft blue if 'jake' isn't in dictionary

    def get_sister_color():
        return CHARACTER_DATA.get("nana", {}).get("color", "#ff9999")  # Pulls #ff9999 from Nana's profile

    # 2. Your player and sibling name getters with color formatting merged in
    def player_name():
        if store.player_gender == "M":
            name = store.brother_name
            color = get_brother_color()
        else:
            name = store.sister_name
            color = get_sister_color()
            
        return f"{{color={color}}}{name}{{/color}}"

    def sibling_name():
        if store.player_gender == "F":
            name = store.brother_name
            color = get_brother_color()
        else:
            name = store.sister_name
            color = get_sister_color()
            
        return f"{{color={color}}}{name}{{/color}}"

    def just_player_name():
        return store.brother_name if store.player_gender == "M" else store.sister_name

    def just_brother():
        return f"{{color={get_brother_color()}}}{store.brother_name}{{/color}}"

    def just_sister():
        return f"{{color={get_sister_color()}}}{store.sister_name}{{/color}}"
