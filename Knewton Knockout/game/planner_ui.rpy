# game/planner_ui.rpy
#
# The school planner look shared by every menu, plus the Relationships page.
# The pictures are in gui/planner/ and the fonts are in fonts/.


# =========================================================
# 1. WHO SHOWS UP ON THE RELATIONSHIPS PAGE
# =========================================================
# The player's sibling is always first. Everyone else appears by themselves the first
# time they speak, in the order the player meets them. You don't need to add anyone here.
#
# A character gets a friendship ruler if there is a variable named after their id.
# For "owen" that is:   default Owen_friendship = 0.2      (0.0 to 1.0)
# Without that variable they are still shown, but with no ruler. The teachers work like this.

# The ids of everyone who has spoken to the player. Stored in save files.
default people_met = []

init python:

    # The part of a character's default sprite to use as a photo (x, y, width, height),
    # about 5 wide for every 6 tall. Anyone who isn't listed uses DEFAULT_CROP,
    # which fits the 20 tall characters (from Marcus to Coach Reed).
    DEFAULT_CROP = (72, 100, 250, 301)
    PHOTO_CROPS = {
        "allenna": (85, 78, 240, 289),
        "celeste": (225, 10, 400, 482),
    }

    PLAYER_PHOTOS = {
        "jake": ("images/characters/student/jake/jake_default.png", (300, 0, 400, 482)),
        "nana": ("images/characters/student/nana/nana_happy.png", (365, 70, 400, 482)),
    }

    # The word shown next to a friendship meter, from highest to lowest.
    RELATIONSHIP_WORDS = [
        (0.7, "Close"),
        (0.4, "Friend"),
        (0.2, "Classmate"),
        (0.0, "Distant"),
    ]

    # Real bold letters for {b} text
    config.font_replacement_map["fonts/Andika-Regular.ttf", True, False] = ("fonts/Andika-Bold.ttf", False, False)

    def relationship_word(points):
        # Rounded, because 0.1 + 0.2 is not exactly 0.3 to a computer
        points = round(points, 2)
        for lowest, word in RELATIONSHIP_WORDS:
            if points >= lowest:
                return word
        return RELATIONSHIP_WORDS[-1][1]

    # The ruler's colour when it is empty, half full and full. It blends in between.
    RULER_COLORS = ("#d9545a", "#f6c445", "#6fae3c")

    def ruler_color(points):
        low, middle, high = [Color(c) for c in RULER_COLORS]
        if points < 0.5:
            return low.interpolate(middle, points * 2)
        return middle.interpolate(high, points * 2 - 1)

    def meet(char_id):
        if char_id in CHARACTER_DATA and char_id not in (BROTHER_ID, SISTER_ID) and char_id not in store.people_met:
            store.people_met = store.people_met + [char_id]

    # Runs every time someone starts to speak
    def meet_speaker(event, **kwargs):
        if event == "begin":
            meet(renpy.get_say_image_tag())

    config.all_character_callbacks.append(meet_speaker)

    # Older saves don't know who was met, so work it out from what they do know
    def meet_from_old_save():
        if getattr(store, "talked_allenna", False):
            meet("allenna")
        if getattr(store, "talked_celeste", False):
            meet("celeste")
        for line in store._history_list:
            meet(getattr(line, "image_tag", None))

    config.after_load_callbacks.append(meet_from_old_save)

    def relationship_people():
        """Everyone on the Relationships page. "points" is None for people without a ruler."""
        sibling_id = BROTHER_ID if store.player_gender == "F" else SISTER_ID
        photo, crop = PLAYER_PHOTOS[sibling_id]
        name = store.brother_name if sibling_id == BROTHER_ID else store.sister_name
        people = [dict(id=sibling_id, name=name, photo=photo, crop=crop, points=store.Sibling_friendship, teacher=False)]

        for char_id in store.people_met:
            if "default" not in CHARACTER_IMAGES.get(char_id, {}):
                continue
            photo = character_image(char_id)
            people.append(dict(
                id=char_id,
                name=CHARACTER_DATA[char_id]["name"],
                photo=photo,
                crop=PHOTO_CROPS.get(char_id, DEFAULT_CROP),
                points=getattr(store, char_id.capitalize() + "_friendship", None),
                teacher="/teacher/" in photo,
            ))

        for person in people:
            if person["points"] is not None:
                person["points"] = min(1.0, max(0.0, person["points"]))
        return people

    def player_photo():
        return PLAYER_PHOTOS["jake" if store.player_gender == "M" else "nana"]

    def player_passion():
        """The dream job the player picked, as (word, icon)."""
        if store.likes_science:
            return ("Science", "images/ui/icons/science_icon.png")
        if store.likes_art:
            return ("Art", "images/ui/icons/art_icon.png")
        if store.likes_games:
            return ("Gaming", "images/ui/icons/gaming_icon.png")
        if store.likes_sports:
            return ("Sports", "images/ui/icons/sports_icon.png")
        if store.likes_influencing:
            return ("Influencer", "images/ui/icons/influencer_icon.png")
        # Only for saves from before influencer was added
        return ("Undecided", None)


# =========================================================
# 2. COLOURS AND FONTS
# =========================================================
init -2:
    define planner.navy = "#173a63"
    define planner.blue = "#2f6bb0"
    define planner.red = "#d9545a"
    define planner.green = "#4e8428"
    define planner.gold = "#b07a00"
    define planner.grey = "#5a6c80"
    define planner.yellow = "#f6c445"
    define planner.paper = "#fffdf6"
    define planner.ink = "#22344a"
    define planner.rule = "#cfe2f3"

    # Anything these fonts can't draw falls back to Ren'Py's own font
    define planner.print_font = FontGroup().add("fonts/Andika-Regular.ttf", 0x20, 0x24f).add("fonts/Andika-Regular.ttf", 0x2010, 0x2026).add("DejaVuSans.ttf", None, None)
    define planner.bold_font = FontGroup().add("fonts/Andika-Bold.ttf", 0x20, 0x24f).add("fonts/Andika-Bold.ttf", 0x2010, 0x2026).add("DejaVuSans.ttf", None, None)
    define planner.hand_font = FontGroup().add("fonts/PatrickHand-Regular.ttf", 0x20, 0x24f).add("fonts/PatrickHand-Regular.ttf", 0x2010, 0x2026).add("DejaVuSans.ttf", None, None)


# =========================================================
# 3. TABS DOWN THE SIDE OF THE PLANNER
# =========================================================
screen planner_tab(name, color, act, target=None, text_color="#ffffff"):

    $ here = target is not None and renpy.get_screen(target) is not None

    button:
        style "planner_tab"
        xpos (1578 if here else 1600)
        xsize (290 if here else 235)
        left_padding (48 if here else 26)
        background Transform(Frame("gui/planner/tab.png", 4, 20, 20, 20), matrixcolor=TintMatrix(planner.paper if here else color))
        hover_background Transform(Frame("gui/planner/tab.png", 4, 20, 20, 20), matrixcolor=TintMatrix(planner.paper if here else color) * BrightnessMatrix(0.0 if here else 0.1))
        action act

        text name style "planner_tab_text" color (planner.navy if here else text_color)


screen navigation():

    vbox:
        ypos 150
        spacing 14

        if not main_menu:
            use planner_tab(_("Relationships"), planner.red, ShowMenu("relationships"), "relationships")
            use planner_tab(_("Quests"), planner.gold, ShowMenu("quest_log_screen"), "quest_log_screen")
            use planner_tab(_("History"), planner.green, ShowMenu("history"), "history")
            use planner_tab(_("Save"), planner.blue, ShowMenu("save"), "save")

        use planner_tab(_("Load"), planner.blue, ShowMenu("load"), "load")
        use planner_tab(_("Preferences"), planner.grey, ShowMenu("preferences"), "preferences")

        if not main_menu:
            null height 46

            if _in_replay:
                use planner_tab(_("End Replay"), planner.navy, EndReplay(confirm=True))
            else:
                use planner_tab(_("Main Menu"), planner.navy, MainMenu())

    fixed:
        ypos 930
        ysize 84
        use planner_tab((_("Back") if main_menu else _("Back to game")), planner.yellow, Return(), None, planner.navy)


# Every menu page is drawn on top of this. "title" goes at the top of the left page.
screen game_menu(title):

    add "gui/planner/page.png"

    use navigation

    text title style "planner_title" pos (148, 92)

    transclude

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


# =========================================================
# 4. THE RELATIONSHIPS PAGE
# =========================================================
screen planner_photo(photo, crop, size):

    frame:
        style "planner_photo"
        add Transform(photo, crop=crop, xysize=size, fit="cover")


screen relationships():

    tag menu

    # The id of the person shown in detail. The sibling is shown first.
    default chosen = None

    $ people = relationship_people()
    $ person = next((i for i in people if i["id"] == chosen), people[0])

    key "K_p" action Return()
    key "K_q" action Return()

    use game_menu(_("Relationships")):

        # Left page: the player's own student card
        fixed:
            style "planner_left"

            fixed:
                xysize (613, 378)
                add "gui/planner/idcard.png"
                text _("Knewton Academy student card") style "planner_card_title"

                $ photo, crop = player_photo()
                add Transform(photo, crop=crop, xysize=(214, 258), fit="cover") pos (30, 86)

                vbox:
                    pos (284, 82)
                    text _("Name") style "planner_small"
                    text just_player_name() style "planner_hand" size 48 substitute False
                    null height 18
                    text _("Passion") style "planner_small"
                    $ passion, passion_icon = player_passion()
                    hbox:
                        spacing 14
                        if passion_icon:
                            add passion_icon xysize (60, 60) fit "contain" yalign 0.5
                        text passion style "planner_hand" size 42 yalign 0.5

            # The player's stats (see StatSheet.rpy)
            vbox:
                ypos 402
                text _("Stats") style "planner_heading" size 34
                null height 6

                for stat in STATS:
                    fixed:
                        xysize (613, min(64, 320 // len(STATS)))
                        text stat_name(stat) style "planner_hand" xpos 8 yalign 0.5
                        text str(get_stat(stat)) style "planner_heading" size 34 xalign 0.98 yalign 0.5
                        add Solid(planner.rule) xysize (613, 2) yalign 1.0

        # Right page: one person in detail, and everyone's portraits below to click on
        fixed:
            style "planner_right"

            hbox:
                spacing 18
                use planner_photo(person["photo"], person["crop"], (200, 241))

                vbox:
                    ysize 273
                    yalign 0.5
                    $ points = person["points"]

                    null height 40
                    text person["name"] style "planner_heading" substitute False

                    if person["teacher"]:
                        text _("Teacher") style "planner_hand"
                    elif points is not None:
                        text relationship_word(points) style "planner_hand"

                    if points is not None:
                        null height 12
                        fixed:
                            xysize (350, 39)
                            add Solid(planner.paper) xysize (350, 39)
                            bar:
                                style "planner_meter"
                                xysize (344, 33)
                                value StaticValue(points, 1.0)
                                left_bar Solid(ruler_color(points))
                            add "gui/planner/ruler.png" xysize (350, 39)

            add Solid(planner.rule) xysize (600, 2) ypos 290
            text _("People you've met") style "planner_small" ypos 302

            fixed:
                pos (0, 346)
                xysize (609, 544)

                vpgrid:
                    style_prefix "planner"
                    cols 5
                    xspacing 5
                    yspacing 6
                    mousewheel True
                    draggable True
                    scrollbars ("vertical" if len(people) > 20 else None)

                    for i in people:
                        button:
                            style "planner_portrait"
                            selected i["id"] == person["id"]
                            action SetScreenVariable("chosen", i["id"])

                            add Transform(i["photo"], crop=i["crop"], xysize=(80, 92), fit="cover") xalign 0.5
                            text i["name"] style "planner_portrait_text" substitute False


# =========================================================
# 5. STYLES
# =========================================================
style planner_tab is default:
    ysize 84
    yalign 0.0
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_tab_text is default:
    font planner.bold_font
    size 27
    yalign 0.5

style planner_left is fixed:
    pos (148, 190)
    xysize (613, 800)

style planner_right is fixed:
    pos (913, 98)
    xysize (609, 892)

style planner_title is default:
    font planner.bold_font
    size 52
    color planner.navy

style planner_heading is default:
    font planner.bold_font
    size 44
    color planner.navy

style planner_text is default:
    font planner.print_font
    size 28
    color planner.ink

style planner_small is default:
    font planner.print_font
    size 25
    color planner.grey

style planner_hand is default:
    font planner.hand_font
    size 36
    color planner.ink

style planner_card_title is default:
    font planner.bold_font
    size 26
    color "#ffffff"
    pos (26, 13)

style planner_photo is default:
    background Frame("gui/planner/photo.png", 24, 24)
    padding (16, 14, 16, 18)

style planner_meter is default:
    xysize (374, 36)
    pos (3, 3)
    left_bar Solid(planner.yellow)
    right_bar Solid(planner.paper)

# The small portraits on the Relationships page
style planner_portrait is default:
    xysize (112, 130)
    padding (0, 5)
    background Solid("#ffffff")
    hover_background Solid("#f6c44566")
    selected_background Solid(planner.yellow)
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_portrait_text is planner_hand:
    size 24
    xalign 0.5
    yalign 1.0

# Scrollbars on planner pages
style planner_vscrollbar is default:
    xsize 12
    bar_vertical True
    bar_invert True
    base_bar Solid(planner.rule)
    thumb Solid(planner.blue)
    unscrollable "hide"

style planner_side is default:
    spacing 14

# The Planner button at the top left of the screen during the game
style planner_button is default:
    xysize (330, 92)
    pos (0, 24)
    left_padding 82
    background "gui/planner/button.png"
    hover_background "gui/planner/button_hover.png"
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_button_text is default:
    font planner.bold_font
    size 28
    color "#ffffff"
    hover_color planner.navy
    ypos 18

# Quest list entries
style planner_list_button is default:
    xfill True
    ysize 76
    padding (20, 0)
    hover_background Solid("#f6c44544")
    selected_background Solid("#f6c44599")
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_list_button_text is planner_hand:
    yalign 0.5

# Save slots
style planner_slot is default:
    xfill True
    ysize 242
    hover_background Solid("#f6c44533")
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_page_button is default:
    padding (11, 4)

style planner_page_button_text is default:
    font planner.bold_font
    size 28
    color planner.grey
    hover_color planner.blue
    selected_color planner.navy
    insensitive_color "#5a6c8066"

# Preferences
style planner_pref_label is default:
    top_margin 20
    bottom_margin 2

style planner_pref_label_text is default:
    font planner.bold_font
    size 28
    color planner.navy

style planner_pref_button is default:
    padding (56, 6, 6, 6)
    foreground Transform("gui/planner/box.png", yalign=0.5)
    selected_foreground Transform("gui/planner/box_done.png", yalign=0.5)
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_pref_button_text is planner_hand:
    hover_color planner.blue
    insensitive_color "#5a6c8066"

style planner_pref_slider is default:
    xysize (540, 32)
    left_bar Frame("gui/planner/slider_full.png", 10, 0)
    right_bar Frame("gui/planner/slider_empty.png", 10, 0)
    thumb "gui/planner/slider_thumb.png"
    thumb_offset 16

# "Are you sure?" popups
style planner_confirm_button is default:
    background Transform(Frame("gui/planner/tab.png", 4, 20, 20, 20), matrixcolor=TintMatrix(planner.blue))
    hover_background Transform(Frame("gui/planner/tab.png", 4, 20, 20, 20), matrixcolor=TintMatrix(planner.navy))
    padding (50, 14)
    activate_sound "audio/sfx/ui_button_click.wav"

style planner_confirm_button_text is planner_tab_text:
    color "#ffffff"
    size 32
