# game/story/ch4_firstClass.rpy

# CHAPTER 4: the tutorial for stats. This file runs the whole school day.
# Each class has its own file, and its own teacher, classmates and stat:
#
#   File                 Teacher       New classmates   Stat (names are in StatSheet.rpy)
#   ch4_1_math.rpy       Mrs. Lim      Owen, Ruby       logic
#   ch4_2_science.rpy    Mr. Tan       Theo, Dev        knowledge
#   ch4_3_art.rpy        Ms. Rivera    Sam              creativity
#   ch4_4_english.rpy    Mr. Harris    Nadia, Kenji     charisma
#   ch4_5_sports.rpy     Coach Reed    Marcus, Zara     fitness
#
# In every class, a good answer gives 2 points, a decent one gives 1, and a poor one gives none.

label ch4_firstClass:

    call init_ch4_quests

    play music "chill_music01.ogg" fadeout 2.0 fadein 2.0
    scene corridor day
    with Fade(1.0, 0.5, 1.0)

    "The bell rings. Doors slam, shoes squeak, and everyone except you seems to know exactly where to go."
    "You unfold your timetable. Math, Science, Art, lunch, English, and P.E."
    "{b}[player_name()]{/b}" "Five classes in one day? On my {i}birthday{/i}?"

    "Psst. It's me again. Here's how classes work."
    "Every class trains a different {b}stat{/b}. Good answers and smart choices earn you points."
    "A wrong answer never takes points away, so don't be scared to guess."
    "Some choices stay locked until a stat is high enough, so every point counts."

    if passion_stat():
        "Lucky for you, your passion gives you a head start. You already have {b}[get_stat(passion_stat())] [stat_name(passion_stat())]{/b}."
    else:
        "You haven't found your passion yet, so you're starting from zero. Nothing wrong with that."

    "How you treat your classmates matters too. They {i}will{/i} remember."

    if took_hint:
        "And yes, this hint is free as well. You're welcome."
    else:
        "I know you said no to hints earlier. This one's compulsory."

    $ quest_mgr.start("main_first_day")

    call ch4_1_math
    call ch4_2_science
    call ch4_3_art
    call ch4_lunch
    call ch4_4_english
    call ch4_5_sports

    jump ch4_end_of_day


# =========================================================
# LUNCH BREAK
# =========================================================
label ch4_lunch:

    scene refectory day
    with fade

    "Lunch! Three classes down, two to go."
    "You stand there with your tray, looking for a seat. A few familiar faces wave at you."

    menu ch4_lunch_seat:
        "Who do you sit with?"

        "Owen and Ruby":
            $ Owen_friendship += 0.1
            $ Ruby_friendship += 0.1
            show owen default at full_body(0.25)
            show ruby happy at full_body(0.75)
            with dissolve
            ruby happy "Sit, sit! Owen was just explaining his lunch schedule."
            owen default "Main course first, then fruit, then four minutes of resting. It's proven to work."
            ruby happy "I ate my dessert first. Watch him try not to say anything."
            owen sad "...It's fine. I'm fine."

        "Theo and Dev":
            $ Theo_friendship += 0.1
            $ Dev_friendship += 0.1
            show theo happy at full_body(0.25)
            show dev happy at full_body(0.75)
            with dissolve
            theo happy "Did you know honey can last for thousands of years?"
            dev happy "Did you know I can make this spoon launch a pea across the room?"
            theo surprised "Please don't."
            "A pea lands in somebody's soup. All three of you look at the ceiling."

        "Allenna and Celeste":
            $ Allenna_friendship += 0.1
            $ Celeste_friendship += 0.1
            show allenna happy at char_spot(0.25, scale=1.5)
            show celeste smirk at char_spot(0.75)
            with dissolve
            celeste smirk "So. Have you started One Piece yet?"
            "{b}[player_name()]{/b}" "You only told me about it this morning!"
            celeste default "That was four hours ago. You could be on episode ten."
            allenna happy "I asked her what it's about once. That was also four hours."

    $ notify_event("They're glad you joined them.", icon="images/ui/icons/relationship_positive.png")
    "The bell rings far too soon."

    return


# =========================================================
# END OF THE DAY
# =========================================================
label ch4_end_of_day:

    play music "a_good_day.ogg" fadeout 2.0 fadein 2.0
    scene gate afternoon
    with Fade(1.0, 0.5, 1.0)

    "The last bell rings, and you walk out of the gate in one piece."

    show sibling happy at sibling_spot with dissolve

    sibling "There you are! You survived! So, how was it?"

    menu ch4_favorite_class:
        sibling "Which class did you like the most?"

        "Math":
            $ favorite_class = "math"
            sibling "Math? With Mrs. Lim? And you're {i}smiling?{/i}"

        "Science":
            $ favorite_class = "science"
            sibling "Did anything explode? It usually does when Dev is around."

        "Art":
            $ favorite_class = "art"
            sibling "I can tell. There's paint on your elbow."

        "English":
            $ favorite_class = "english"
            sibling "Did Mr. Harris do the thing about chalk? He always does the thing about chalk."

        "P.E.":
            $ favorite_class = "sports"
            sibling "So that's why you look like you've been through a washing machine."

    if any(player_stats.values()):
        "You think back on everything you did today. Your best stat is {b}[stat_name(best_stat())]{/b}!"
    else:
        "You think back on everything you did today. Your stats didn't move at all. That takes a special kind of talent."
    "Your points so far: [stat_summary()]."

    sibling "Anyway, I said we'd talk about cake if you survived. And you survived."
    "{b}[player_name()]{/b}" "Finally. The most important subject of the day."

    # Chapter 5 isn't written yet. When it is, replace everything below with a jump to it.
    stop music fadeout 2.0
    scene black
    with fade

    centered "{size=60}{color=#ffffff}To be continued...{/color}{/size}"

    return


# Remembered for later chapters: "math", "science", "art", "english" or "sports"
default favorite_class = None
