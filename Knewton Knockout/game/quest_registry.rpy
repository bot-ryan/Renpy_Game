# game/quest_registry.rpy

# TO DO: work on quest memory saving not affecting old saves



# =========================================================
# MASTER QUEST REGISTRY & INITIALIZATION
# =========================================================
label init_quests:
    python:
        # -------------------------------------------------
        # MAIN QUEST 1: Chapter 3 Courtyard Introductions
        # -------------------------------------------------
        quest_mgr.register(Quest(
            id="main_courtyard",
            title="Making the Rounds",
            category="Main Quest",
            desc="Get acquainted with your new classmates in the courtyard before class starts.",
            steps=[
                "Talk to Allenna in the courtyard.",   # Index 0
                "Talk to Celeste in the courtyard.",   # Index 1
                "Head inside to class."                # Index 2
            ],
            reward_text="Unlocks Chapter 3 Story Progression"
        ))

        # -------------------------------------------------
        # CONDITIONAL SIDE QUEST 1
        # -------------------------------------------------
        quest_mgr.register(Quest(
            id="side_allenna_snack",
            title="A Favor for Allenna",
            category="Side Quest",
            desc="Allenna mentioned she forgot her morning snack. See if you can find something for her.",
            steps=[
                "Ask Celeste if she has spare food.",  # Index 0
                "Deliver the snack to Allenna."        # Index 1
            ],
            reward_text="Increased affection with Allenna"
        ))

    return


# =========================================================
# CHAPTER 4 QUEST
# =========================================================
# Called at the start of chapter 4, so it also works for saves made before this quest existed.
label init_ch4_quests:
    python:
        quest_mgr.register(Quest(
            id="main_first_day",
            title="First Day of Class",
            category="Main Quest",
            desc="Get through all five classes on your first day at Knewton Academy.",
            steps=[
                "Go to Math class.",                   # Index 0
                "Go to Science class.",                # Index 1
                "Go to Art class.",                    # Index 2
                "Go to English class.",                # Index 3
                "Go to P.E. class."                    # Index 4
            ],
            reward_text="Your first stat points"
        ))

    return
