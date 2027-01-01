# game/story/ch1_intro.rpy

label ch1_intro:

    play music "a_good_day.ogg" fadeout 2.0 fadein 2.0
    scene mc_bedroom_morning
    show sibling happy at sibling_spot
    
    with Fade(1.0, 1.0, 1.0)

    sibling "Happy birthday, {b}[player_name()]{/b}! Today is a very special day for you!"

    # Link back to the dream
    sibling "You were talking in your sleep again, by the way. You kept asking who you are."
    "{b}[player_name()]{/b}" "...Did I ever get an answer?"
    sibling "You snored. So, not really."

    # The sibling reacts to the passion picked in the dream
    if likes_science:
        sibling "Also, whatever you left bubbling on your desk last night, I put it outside. It was starting to glow."
    elif likes_art:
        sibling "Also, you have paint on your cheek. Did you fall asleep drawing again?"
    elif likes_games:
        sibling "Also, were you up all night gaming again? I could hear you yelling at the final boss."
    elif likes_sports:
        sibling "Also, no more midnight push-ups, please. I could feel the floor shaking from my room."
    elif likes_influencing:
        sibling "Also, you left your ring light on all night. I woke up at 3 a.m. and thought it was sunrise."
    else:
        sibling "And don't look so worried. Nobody expects you to have your whole life planned out before breakfast."

    menu changenameorgender:
        sibling "Are you excited to start your first day at Knewton Academy?"

        "Yes! I can't wait to start my first day at Knewton Academy!":
            show sibling happy with dissolve
            sibling "That's the spirit! Let's get going!"
            jump ch1_confirm

        "Honestly... I'm scared.":
            show sibling surprised with dissolve
            sibling "Scared? You? Of what?"
            "{b}[player_name()]{/b}" "What if everyone there already knows who they are... except me?"
            show sibling happy with dissolve
            sibling "Then they're all pretending. Trust me, nobody has that figured out on day one."
            sibling "And you won't be walking in there alone. We're going together, remember?"
            jump ch1_confirm

        "My name isn't {b}[player_name()]{/b}...":
            show sibling surprised with dissolve
            sibling "Oh no! I'm so sorry! What should I call you then?"

            # 1. Grab current active name for the text box default
            $ current_name = just_player_name()
            # Restrict maximum input length to 12 characters
            $ new_name = renpy.input("What is your real name?", default=current_name, length=12, exclude="[]{}").strip()

            # 2. Fallback if the user leaves the text box blank
            if not new_name:
                $ new_name = current_name

            # 3. Save to the actual target variable based on gender
            if player_gender == "M":
                $ brother_name = new_name
            else:
                $ sister_name = new_name

            show sibling happy with dissolve
            sibling "Got it! Let's try that again!"
            show sibling happy at sibling_spot
            sibling "Happy birthday, {b}[player_name()]{/b}!"

            jump changenameorgender

        "(Switch to [sibling_name()])":
            # 1. Flip gender state
            if player_gender == "M":
                $ player_gender = "F"
            else:
                $ player_gender = "M"

            # 2. React to the change (ConditionSwitch updates the sprite automatically!)
            show sibling surprised with dissolve
            sibling "Oh, my mistake! So you're {b}[player_name()]{/b}, and I'm {b}[sibling_name()]{/b}!"

            show sibling happy at sibling_spot
            
            # 3. Loop back to re-confirm or allow further tweaks
            jump changenameorgender

# Shared by the excited and scared answers
label ch1_confirm:

    # 1. Build the summary text message
    $ summary_msg = (
        f"CHARACTER SUMMARY:\n"
        f"• Your Name: {player_name()}\n"
        f"• You are a: {'Boy' if player_gender == 'M' else 'Girl'}\n"
        f"WARNING: Once you proceed, these choices CANNOT be changed again.\n\n"
        f"Are you sure you want to continue?"
    )

    # 2. Open the built-in Ren'Py GUI popup box
    if renpy.confirm(summary_msg):
        # Player pressed 'Yes' / Confirmed
        sibling "Great! Off to school we go!"
        jump ch2_toKnewton
    else:
        # Player pressed 'No' / Wants to edit
        jump changenameorgender
