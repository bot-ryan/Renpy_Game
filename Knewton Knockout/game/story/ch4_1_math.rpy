# game/story/ch4_1_math.rpy
# Teacher: Mrs. Lim (strict, but fair)
# Classmates: Owen (a worrier who plans everything), Ruby (bold, allergic to rules)
# Stat: logic

default solved_puzzle = False    # True if the player solved Mrs. Lim's puzzle. Remembered for later chapters.

label ch4_1_math:

    scene classroom day
    with fade

    "{b}First class: Math{/b}"
    "You pick an empty desk. The boy next to you is lining up his pens from longest to shortest."

    show owen default at full_body(0.25) with dissolve

    owen default "Oh! Hi. I'm Owen. You're sitting in seat 14. That's a good seat. I made a chart."
    owen sad "Sorry. I get a bit nervous on first days, so I planned for everything. Except for talking to someone."

    menu ch4_owen_choice:
        "What do you say to Owen?"

        "\"It's my first day too. Let's be nervous together.\"":
            $ Owen_friendship += 0.1
            $ notify_event("Owen feels a lot better.", icon="images/ui/icons/relationship_positive.png")
            owen happy "Really? Okay. I'll add that to the plan."

        "\"Can I see the chart?\"":
            $ Owen_friendship += 0.1
            $ notify_event("Owen is thrilled.", icon="images/ui/icons/relationship_positive.png")
            owen surprised "You want to see it? Nobody ever wants to see it!"
            owen happy "So, the blue squares are seats with good light..."

        "\"That's a bit weird.\"":
            $ Owen_friendship -= 0.1
            $ notify_event("Owen feels embarrassed.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            owen sad "...I'll put the chart away."

    show ruby happy at full_body(0.75) with dissolve

    ruby happy "New kid! I'm Ruby. Quick tip: Mrs. Lim can hear you chewing gum from the car park."
    ruby default "I've tested it. Twice."

    hide owen
    hide ruby
    show lim default at full_body
    with dissolve

    "The room goes silent before the door even finishes opening."

    lim default "Good morning. I am Mrs. Lim. You will sit up straight, and you will show your working."
    lim default "We have a new student today. Welcome, [just_player_name()]. Let us see how you think."
    "She writes on the board: {b}2, 6, 12, 20, ...{/b}"

    menu ch4_math_question:
        lim "What number comes next?"

        "28":
            lim default "Not quite. You added 8 again. But look at the gaps: 4, 6, 8. The next gap is 10."
            lim default "So the answer is 30. Write it down, dear."

        "30":
            $ add_stat("logic", 2)
            lim happy "Correct. The gaps are 4, 6 and 8, so the next one is 10. Very good."

        "\"I'm not sure. Could you give me a clue?\"":
            $ add_stat("logic", 1)
            lim default "An honest answer. Look at the gaps between the numbers: 4, 6, 8..."
            "{b}[player_name()]{/b}" "So the next gap is 10... and that makes 30!"
            lim happy "There we are. Asking is never a mistake."

    lim default "Now, a problem for the whole class. A bag costs 40 dollars. It is half price."
    lim default "Then the shop takes another half off the {i}new{/i} price. What do you pay?"

    hide lim
    show owen default at full_body(0.25)
    show ruby default at full_body(0.75)
    with dissolve

    ruby happy "Easy. Half plus half is everything. The bag's free."
    owen sad "I don't think that's right... but she sounds so sure."

    menu ch4_math_bag:
        "Mrs. Lim is looking at you. What's your answer?"

        "\"It's free!\"":
            ruby happy "See? They agree with me!"
            show lim default at full_body with dissolve
            lim default "If you find this shop, do tell me. Half of 40 is 20, and half of 20 is 10. You pay 10 dollars."
            ruby surprised "Huh. So I {i}wasn't{/i} supposed to get that bag for free."

        "\"10 dollars. Half of 40 is 20, and half of 20 is 10.\"":
            $ add_stat("logic", 2)
            show lim happy at full_body with dissolve
            lim happy "Correct, and you showed your working. I may have to smile."
            owen happy "That's what I got too!"

        "\"Owen, what did you get?\"":
            $ add_stat("logic", 1)
            $ Owen_friendship += 0.1
            $ notify_event("Owen feels included.", icon="images/ui/icons/relationship_positive.png")
            owen surprised "Me? Um. 20 after the first half, then... 10 dollars?"
            show lim happy at full_body with dissolve
            lim happy "10 dollars is correct. Good teamwork, both of you."

    lim default "We have a few minutes left. Time for my puzzle. In twenty years, not one student has solved it."
    lim default "A hall has 100 closed lockers, and 100 students walk past them, one by one."
    lim default "The first student touches every locker. The second touches every 2nd one, the third every 3rd one, and so on."
    lim default "Touching a locker opens it if it is closed, and closes it if it is open. At the end, how many lockers are open?"
    owen surprised "A hundred lockers? I'm going to need a bigger chart."

    # The locked choice needs 5 Logic. This class gives up to 4 points before it,
    # so only a player with a passion for games (who starts with 3) can get there.
    menu ch4_math_puzzle:
        "Mrs. Lim holds out the chalk. What do you do?"

        "Solve the puzzle nobody has ever solved" (logic=5):
            $ solved_puzzle = True
            "You start small, with just ten lockers. Only 1, 4 and 9 stay open. Wait. You know those numbers."
            "{b}[player_name()]{/b}" "They're square numbers! All the rest get touched an even number of times, so they end up closed."
            "{b}[player_name()]{/b}" "There are ten square numbers up to 100. So ten lockers are open!"
            "The chalk slips out of Mrs. Lim's hand. Then she does something nobody in this room has ever heard. She laughs."
            lim happy "Ten! Twenty years, and it took you five minutes. Wonderful!"
            owen surprised "She laughed. I don't have a plan for that."
            ruby surprised "Forget the lockers. How did you do {i}that?{/i}"

        "Take a guess":
            "{b}[player_name()]{/b}" "Um... fifty?"
            lim default "No, but a brave try. Twenty years, and my record still stands."
            ruby happy "One day, Mrs. Lim. One day."

    "The bell rings. Nobody moves until Mrs. Lim nods."

    menu ch4_ruby_choice:
        ruby default "I drew a mustache on the poster at the back. If she asks, you saw nothing, right?"

        "\"Saw what?\"":
            $ Ruby_friendship += 0.1
            $ notify_event("Ruby trusts you.", icon="images/ui/icons/relationship_positive.png")
            ruby happy "Oh, I like you."

        "\"I won't lie for you, but I'll help you clean it.\"":
            $ Ruby_friendship += 0.1
            $ notify_event("Ruby respects that.", icon="images/ui/icons/relationship_positive.png")
            ruby surprised "Ugh, a good person. Fine. You get the tissues."

        "\"Mrs. Lim! Ruby drew on the poster!\"":
            $ Ruby_friendship -= 0.1
            $ notify_event("Ruby will remember that.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            ruby angry "Wow. First day, and you're already a snitch."
            show lim default at full_body
            lim default "I know, dear. I saw her do it."

    $ quest_mgr.complete_step("main_first_day", 0)

    return
