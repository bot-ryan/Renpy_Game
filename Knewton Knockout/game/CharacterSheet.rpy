# game/CharacterSheet.rpy

# HOW TO USE THIS SHEET
#
# Add an expression to a character:
#   Save the picture as images/characters/student/nana/nana_sleepy.png
#   Then write:  show nana sleepy     or:  nana sleepy "Zzz..."
#   There is nothing to change in this file.
#
# Add a new character:
#   1. Add them to CHARACTER_DATA below.
#   2. Put their pictures in images/characters/student/<id>/ (or adult/<id>/),
#      named <id>_<expression>.png. Give everyone a <id>_default.png.
#
# Place a character on the screen:
#   show celeste happy at char_spot(0.75)               (0.0 is left, 1.0 is right)
#   show allenna happy at char_spot(0.25, scale=1.5)    (1.5 times bigger)
#
# Make a character clickable, inside a screen:
#   use character_button("celeste", 0.75)

init python:
    # 1. The ids of the brother and sister (the player is one, the sibling is the other)
    BROTHER_ID = "jake"
    SISTER_ID = "nana"

    # 2. Master character database
    CHARACTER_DATA = {
        "nana": {
            "name": "Nana",
            "gender": "Female",
            "color": "#d6518c",
            "random_dialogues": [
                "Hihi",
                "Ugh, when's there gonna be a new quest..!"
            ]
        },

        "jake": {
            "name": "Shakey",
            "gender": "Male",
            "color": "#6f74dd",
            "random_dialogues": [
                "Wanna play a game of pickup?",
                "Let me think... (he forgot what to say)"
            ]
        },

        "aiko": {
            "name": "Aiko",
            "gender": "Female",
            "color": "#d94747",
            "random_dialogues": [
                "I'm Aikokokokoko",
                ""
                
            ]
        },

        "allenna": {
            "name": "Allenna",
            "gender": "Female",
            "color": "#d94747",
            "random_dialogues": [
                "holeh moleh.",
                "UHH i think it's a carrot..",
                "OH LOWRD HAGE MERCY",
                "i like apples and bananas :9 "
            ]
        },

        "celeste": {
            "name": "Celeste",
            "gender": "Female",
            "color": "#d94747",
            "random_dialogues": [
                "I LOVE SANJI!!!!",
                "Konnichiwassup",
                "I'm a man bruh.",
            ]
        }
    }

    # 3. Find every character picture: images/characters/<group>/<id>/<id>_<expression>.png
    #    CHARACTER_IMAGES["nana"]["happy"] is the path to nana_happy.png
    def find_character_images():
        found = {char_id: {} for char_id in CHARACTER_DATA}
        for path in sorted(renpy.list_files()):
            parts = path.split("/")
            if len(parts) != 5 or parts[:2] != ["images", "characters"]:
                continue
            char_id = parts[3]
            name, dot, extension = parts[4].rpartition(".")
            if char_id not in found or extension.lower() not in ("png", "webp", "jpg", "jpeg"):
                continue
            if name.startswith(char_id + "_"):
                found[char_id][name[len(char_id) + 1:].lower()] = path
        return found

    CHARACTER_IMAGES = find_character_images()

    # Path to a character's picture, for use in screens
    def character_image(char_id, emotion="default"):
        return CHARACTER_IMAGES[char_id][emotion]

    # 4. Boot registration loop
    for char_id, data in CHARACTER_DATA.items():
        # Automatically creates character variables (e.g., define nana = Character(...))
        char_obj = Character(data["name"], color=data.get("color", "#ffffff"), image=char_id)
        setattr(store, char_id, char_obj)

        # Automatically registers images (e.g., image nana default = "...")
        for emotion, path in CHARACTER_IMAGES[char_id].items():
            renpy.image((char_id, emotion), path)

    # 5. "sibling" shows the brother or the sister, whichever one the player isn't.
    #    It has every expression that both of them have.
    for emotion, brother_path in CHARACTER_IMAGES[BROTHER_ID].items():
        if emotion in CHARACTER_IMAGES[SISTER_ID]:
            renpy.image(("sibling", emotion), ConditionSwitch(
                "player_gender == 'F'", brother_path,
                "True", CHARACTER_IMAGES[SISTER_ID][emotion]
            ))

    # Helper function to speak a random line from the character's list
    def speak_random(char_id):
        if char_id in CHARACTER_DATA and CHARACTER_DATA[char_id].get("random_dialogues"):
            lines = CHARACTER_DATA[char_id]["random_dialogues"]
            chosen_line = renpy.random.choice(lines)
            char_obj = getattr(store, char_id)
            renpy.say(char_obj, chosen_line)

    # 6. Player pronouns
    class PronounSet:
        def __init__(self, is_player=True):
            self.is_player = is_player

        def _is_male(self):
            # Player is male if gender == "M", sibling is male if gender == "F"
            if self.is_player:
                return store.player_gender == "M"
            return store.player_gender == "F"

        # Subject (he / she)
        @property
        def he(self):
            return "he" if self._is_male() else "she"

        @property
        def He(self):
            return self.he.capitalize()

        # Object (him / her)
        @property
        def him(self):
            return "him" if self._is_male() else "her"

        @property
        def Him(self):
            return self.him.capitalize()

        # Possessive (his / her)
        @property
        def his(self):
            return "his" if self._is_male() else "her"

        @property
        def His(self):
            return self.his.capitalize()

# =========================================================
# REN'PY STATEMENTS (MUST BE OUTSIDE THE init python BLOCK)
# =========================================================

# 1. Generic Character speaker that uses sibling_name()
define sibling = Character("[sibling_name()]", image="sibling")

# 2. For character pronouns
define p = PronounSet(is_player=True)
define s = PronounSet(is_player=False)

# 3. Where a character stands. Bottom centre at normal size unless you say otherwise.
transform char_spot(x=0.5, y=1.0, scale=1.0):
    zoom scale
    xalign x
    yalign y

# The sibling's pictures are taller than the screen, so line up the top instead
transform sibling_spot:
    char_spot(y=0.0)

# 4. A character you can click. Returns their id, e.g. "allenna".
screen character_button(char_id, x=0.5, scale=1.0, emotion="default"):
    $ picture = character_image(char_id, emotion)

    imagebutton:
        idle picture
        hover Transform(picture, matrixcolor=BrightnessMatrix(0.15))
        at Transform(zoom=scale) # <--- Apply zoom to the button itself!
        xalign x
        yalign 1.0
        focus_mask True
        action Return(char_id)
