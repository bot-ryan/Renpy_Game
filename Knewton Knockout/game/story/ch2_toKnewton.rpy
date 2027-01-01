# game/story/ch2_toKnewton.rpy

# Remembered for later chapters
default Sibling_friendship = 0.8   # from 0.1 to 1.0, same as the others in variables.rpy
default knows_route = False        # True if the player got the T-junction question right
default took_hint = False          # True if the player accepted the hint at the gate

label ch2_toKnewton:

    play music "chill_music01.ogg" fadeout 2.0 fadein 2.0
    scene neighborhood 1 day
    with Fade(1.0, 2.0, 1.0)
    
    pause 1.0

    "The sun is up, yet the air is still and calm. It would feel like any other day, if it wasn't [player_name()]'s birthday {i}and{/i} first day at Knewton Academy."
    "Knewton Academy is just a few minutes away, so [player_name()] and [sibling_name()] are walking there."
    "If it rained, their parents would drive them instead. Luckily, there isn't a cloud worth worrying about."

    show sibling happy at sibling_spot with dissolve

    sibling "Birthday and first day of school, all at once. What are you looking forward to the most?"

    menu ch2_feeling:
        "Walking to school with you.":
            $ Sibling_friendship += 0.1
            $ notify_event("[sibling_name()] will remember that.", icon="images/ui/icons/relationship_positive.png")
            sibling "Aww! Okay, who are you, and what did you do with my sibling?"
            sibling "I like it too, you know. Don't tell anyone I said that."

        "Everything! I'm ready for anything!":
            show sibling surprised
            sibling "Whoa, okay! Save some of that energy for class!"
            show sibling happy

        "The birthday cake, obviously.":
            $ Sibling_friendship += 0.1
            $ notify_event("[sibling_name()] laughed at your joke.", icon="images/ui/icons/relationship_positive.png")
            sibling "Hahaha! Survive today first, then we'll talk about cake."

    sibling "Now pay attention to the way we're going. You'll need to know it by heart!"

    "The route to Knewton Academy is pretty straightforward. First, they walk across the neighborhood..."

    scene neighborhood 2 day with dissolve

    "then they make a turn to the {b}left{/b}, as that's the only turn they can make."

    scene neighborhood 3 day with dissolve

    "After a few minutes, they reach a T-junction. Here, they have to make a {b}right{/b} turn."

    scene playground 3 day with dissolve

    "Then, they pass by the playground. [player_name()] plays football with [p.his] friends here, every single day!"
    if likes_sports:
        "Since [player_name()] is naturally athletic, [p.he] would always be the top player in the neighborhood."
        "[p.His] stamina and agility would allow [p.him] to make the most impressive moves on the field."
    elif likes_games:
        "Since [player_name()] is a gamer, [p.he] would get too ambitious and make unrealistic moves such as trying to score a goal from the other side of the field."
        "It never worked, but [p.he] would always try to do it anyway."
        "[p.His] friends wouldn't mind, as long as [p.he] was willing to retrieve the ball."
    elif likes_science:
        "Since [player_name()] is a science nerd, [p.he] is somehow able to calculate the trajectory of the ball and make a perfect pass every time..."
        "assuming that [p.he] doesn't have to put in much power, as [p.he] is not very athletic."
    elif likes_art:
        "However, [player_name()] would often get distracted by the beautiful scenery around the playground, and would often forget that [p.he] was supposed to be playing football."
        "Fortunately, [p.his] friends found it hilarious."
    elif likes_influencing:
        "Since [player_name()] is a future influencer, [p.he] would often stop in the middle of a game to film it."
        "[p.His] friends pretended to be annoyed, but they always wanted to know how many likes they got."
    else:
        "[player_name()] is neither good nor bad at sports."
        "So naturally, [p.he] would blend in with [p.his] friends, but [p.he] never stood out amongst them either."

    show sibling happy at sibling_spot with dissolve

    if likes_sports:
        sibling "I bet you were thinking of a way to make this walk into a sports challenge, weren't you?"
    elif likes_games:
        sibling "I bet you were thinking of a way to make this walk into a game, weren't you?"
    elif likes_science:
        sibling "I bet you've already calculated how many steps are left. Don't tell me."
    elif likes_art:
        sibling "You're staring at the trees again, aren't you? Come on, you can draw them later!"
    elif likes_influencing:
        sibling "You've been filming this whole walk, haven't you? Please tell me you got my good side."
    else:
        sibling "Maybe you'll find your thing at Knewton. No rush, though."

    scene gate day with dissolve

    "Finally, they reach the gate to Knewton Academy."

    show sibling happy at sibling_spot with dissolve

    sibling "Here we are! Quick test, before I let you go."

    menu ch2_route_test:
        sibling "Which way did we turn at the T-junction?"

        "Left":
            show sibling surprised
            sibling "Left?! You'd end up on the other side of town! It's {b}right{/b} at the T-junction."
            show sibling happy

        "Right":
            $ knows_route = True
            $ Sibling_friendship += 0.1
            $ notify_event("[sibling_name()] is impressed.", icon="images/ui/icons/relationship_positive.png")
            sibling "Yes! See, you were listening!"

        "There was a T-junction?":
            show sibling surprised
            sibling "You're kidding. It's {b}right{/b} at the T-junction. Right!"
            show sibling happy

    sibling "Okay, I have to get to my own class. Go and make some friends. Happy birthday, [player_name()]!"

    hide sibling with dissolve

    "And just like that, [player_name()] is standing at the gate alone."

    menu freehint:
        "Psst... [player_name()]! Would you like a hint?"

        "Okay...?":
            jump ch2_give_hint

        "No thanks!":
            pass

    menu ch2_hint_confirm:
        "Are you sure? You might regret it later if you don't take the hint!"

        "Fine, tell me.":
            jump ch2_give_hint

        "I'm sure.":
            "Suit yourself!"
            jump ch2_to_school

    label ch2_give_hint:
        $ took_hint = True
        "I'm not supposed to give out hints like this but..."
        "make sure you remember the route to school! [sibling_name()] might not be around to help you if you forget!"
        "Also, choices matter in this game, so choose wisely. And keep an eye on your quests!"

    label ch2_to_school:
        "Anyway, have fun!"

    jump ch3_meetingPeople
