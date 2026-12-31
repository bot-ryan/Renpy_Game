# game/story/ch3_meetingPeople.rpy

default talked_allenna = False
default talked_celeste = False
default ch3_class_open = False    # True once the "Go to class" button has appeared

# Where the girls stand while you talk to them
transform ch3_talk_allenna(x=0.5):
    zoom 2.0
    xanchor 0.5
    xpos x
    yanchor 0.0
    ypos 12

transform ch3_talk_celeste:
    zoom 1.3
    xalign 0.5
    yalign 1.0

# Allenna's drawing, on a sheet of white paper
image ch3_drawing = Composite(
    (1087, 763),
    (0, 0), Solid("#ffffff"),
    (20, 20), "images/props/allenna_drawing.jpg"
)

transform ch3_show_drawing:
    zoom 0.85
    xpos 950
    ypos 110

# =========================================================
# 1. CLICKABLE SCREEN FOR THIS SCENE
# =========================================================
screen ch3_interact():
    imagebutton:
        idle "images/characters/student/allenna/allenna_default.png"
        hover Transform("images/characters/student/allenna/allenna_default.png", matrixcolor=BrightnessMatrix(0.15))
        at Transform(zoom=1.5) # <--- Apply zoom to the button itself!
        xalign 0.25
        yalign 1.0
        focus_mask True
        action Return("allenna")

    
    imagebutton:
        idle "images/characters/student/celeste/celeste_default.png"
        hover Transform("images/characters/student/celeste/celeste_default.png", matrixcolor=BrightnessMatrix(0.15))
        xalign 0.75
        yalign 1.0
        focus_mask True
        action Return("celeste")

    # Only appears once you've talked to both girls
    if talked_allenna and talked_celeste:
        textbutton _("Go to class"):
            style "choice_button"
            text_style "choice_button_text"
            xalign 0.5
            ypos 150
            xsize 440
            activate_sound "audio/sfx/ui_button_click.wav"
            action Return("class")


# Same as the normal choices, but on the left so the drawing stays visible
screen ch3_drawing_choice(items):
    style_prefix "choice"

    vbox:
        xanchor 0.0
        xpos 50
        ypos 628

        for i in items:
            textbutton i.caption action i.action xsize 840


# =========================================================
# 2. CHAPTER STORY FLOW
# =========================================================
label ch3_meetingPeople:

    stop music fadeout 2.0
    #play music "chill_music01.ogg" fadein 2.0
    scene courtyard2 day
    with Fade(1.0, 1.0, 1.0)

    show allenna_default with dissolve:
        zoom 1.5
        xalign 0.25
        yalign 1.0

    show celeste_default with dissolve:
        xalign 0.75
        yalign 1.0

    pause 0.5

    "You reach the school's courtyard, where you see two students standing nearby. They seem friendly and approachable."
    "You should probably talk to them to get to know them better. You can click on either of them to start a conversation."
    "Talk to both of them before going to class! You're forced to do this, cause it's part of the main quest..."
    "Press (P) or click the Planner button at the top left to check your quests if you forget what to do next."

    if player_gender == "M":
        "I know you're a dude... but don't be an introvert! Just go talk to them!"
    else:
        "Don't be shy! They're girls, so just go talk to them! #girlpower"

    $ quest_mgr.start("main_courtyard") # start the first main quest

    # --- EXPLORATION LOOP ---
    label .explore_loop:

        # The first time you're back here after talking to both girls
        if talked_allenna and talked_celeste and not ch3_class_open:
            $ ch3_class_open = True
            scene courtyard2 day
            "You've talked to both students! Click {b}Go to class{/b} whenever you're ready."
            "You can still chat with them before you go."

        scene courtyard2 day

        # Show screen and wait for player to click a character
        call screen ch3_interact

        # --- TALK TO ALLENNA ---
        if _return == "allenna":
            scene courtyard2 day
            show allenna happy at ch3_talk_allenna
            with dissolve

            if talked_allenna:
                $ speak_random("allenna")
            else:
                call ch3_first_talk_allenna
                # Complete Step 1 specifically (index 0)
                $ quest_mgr.complete_step("main_courtyard", 0)

        # --- TALK TO CELESTE ---
        elif _return == "celeste":
            scene courtyard2 day
            show celeste default at ch3_talk_celeste
            with dissolve

            if talked_celeste:
                $ speak_random("celeste")
            else:
                call ch3_first_talk_celeste
                # Complete Step 2 specifically (index 1)
                $ quest_mgr.complete_step("main_courtyard", 1)

        # --- GO TO CLASS ---
        elif _return == "class":
            jump ch3_go_to_class

        jump .explore_loop


# =========================================================
# 3. ALLENNA'S FIRST CONVERSATION
# =========================================================
label ch3_first_talk_allenna:

    $ talked_allenna = True

    allenna happy "Hey there! You must be new here. I'm Allenna, nice to meet you!"
    allenna "During the term break, I went to a magic show in Mexico."
    allenna "The magician told us that he would disappear on a count of 3."
    allenna think "He counted... 'uno... dos...'"
    allenna happy "Then he disappeared, without a tres!"

    menu AllennaChoice01:
        allenna "Get it? Hahaha!"

        "Laugh at her joke":
            $ Allenna_friendship += 0.1
            $ notify_event("Allenna appreciates you.", icon="images/ui/icons/relationship_positive.png")
            allenna happy "Finally, someone who appreciates fine comedy!"

        "\"I don't speak Spanish.\"":
            allenna think "Ah. It's a lot funnier if you can count to three in Spanish."

        "Poker face":
            $ Allenna_friendship -= 0.1
            $ notify_event("Allenna feels offended.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            allenna angry "Hey! Don't judge my humor!"

    # --- Her drawing ---
    allenna think "Anyway! I'm an art student, so I have to show you this."

    show allenna happy at ch3_talk_allenna(0.25)
    show ch3_drawing at ch3_show_drawing
    with dissolve

    allenna "Ta-da! I drew this one myself."

    if likes_art:
        # Only for players who dreamed of being a generational artist
        "Allenna notices the sketchbook sticking out of your bag."

        menu AllennaChoice02Artist (screen="ch3_drawing_choice"):
            allenna shocked "Wait, you're an artist too?!"

            "\"Let's draw something together!\"":
                $ Allenna_friendship += 0.1
                $ notify_event("Allenna found an art buddy.", icon="images/ui/icons/relationship_positive.png")
                allenna happy "Yes! You do the trees, I'll do the waterfall. Deal?"

            "\"I'm still learning.\"":
                allenna think "Same here. Don't tell anyone, but I redrew that bridge five times."

            "\"Yes, and mine is better.\"":
                $ Allenna_friendship -= 0.1
                $ notify_event("Allenna feels hurt.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
                allenna shocked "Wow. Okay. I didn't know it was a competition."

    else:
        menu AllennaChoice02 (screen="ch3_drawing_choice"):
            allenna "What do you think of this drawing?"

            "\"It's great!\"":
                $ Allenna_friendship += 0.1
                $ notify_event("Allenna loves the compliment.", icon="images/ui/icons/relationship_positive.png")
                allenna happy "You think so?! I'm putting that on my gravestone!"

            "\"It's... a nice bridge.\"":
                allenna think "It is a nice bridge. There's also a whole waterfall, but sure."

            "\"Did a toddler draw this?\"":
                $ Allenna_friendship -= 0.1
                $ notify_event("Allenna feels hurt.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
                allenna shocked "A toddler?! I spent three weeks on those trees!"

    hide ch3_drawing
    show allenna happy at ch3_talk_allenna
    with dissolve

    allenna happy "Well, I'll be around. See you in class!"

    return


# =========================================================
# 4. CELESTE'S FIRST CONVERSATION
# =========================================================
label ch3_first_talk_celeste:

    $ talked_celeste = True

    celeste default "Oh, a new face. I'm Celeste."
    celeste smirk "Before we go any further, I have one very important question."

    menu CelesteChoice01:
        celeste "Do you watch One Piece?!"

        "\"Of course! It's the best!\"":
            $ Celeste_friendship += 0.1
            $ notify_event("Celeste found a fellow fan.", icon="images/ui/icons/relationship_positive.png")
            celeste happy "I knew it! I had a good feeling about you!"

        "\"No, but I've heard of it.\"":
            celeste default "That's okay. It's only over a thousand episodes. You can catch up by Monday."

        "\"Anime is for kids.\"":
            $ Celeste_friendship -= 0.1
            $ notify_event("Celeste is hurt.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            celeste sad "For kids? It has made me cry more than once, and I'm not a kid."

    celeste smirk "Okay, next question. Think carefully."

    menu CelesteChoice02:
        celeste "Who's the best Straw Hat?"

        "\"Sanji, obviously.\"":
            $ Celeste_friendship += 0.1
            $ notify_event("Celeste approves of your taste.", icon="images/ui/icons/relationship_positive.png")
            celeste happy "SANJI! Yes! The suit, the kicks, the cooking! Finally, someone gets it!"

        "\"Luffy!\"":
            celeste default "The captain. A safe answer. I'll allow it."

        "\"Anyone but Sanji.\"":
            $ Celeste_friendship -= 0.1
            $ notify_event("Celeste will remember that.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            celeste angry "Anyone BUT Sanji?! Take that back!"

    celeste default "Anyway, class is starting soon. Don't be late."

    return


# =========================================================
# 5. GOING TO CLASS (END OF CHAPTER 3)
# =========================================================
label ch3_go_to_class:

    scene corridor day
    with fade

    # Complete Step 3 (Head inside to class) and finish the main quest!
    $ quest_mgr.complete_step("main_courtyard", 2)

    "You head inside for your very first class at Knewton Academy."

    # Chapter 4 isn't written yet. When it is, replace everything below with a jump to it.
    scene black
    with fade

    centered "{size=60}{color=#ffffff}To be continued...{/color}{/size}"

    return
