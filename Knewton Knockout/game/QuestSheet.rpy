# game/QuestSheet.rpy

# =========================================================
# 1. QUEST CLASS & QUEUE ENGINE
# =========================================================
init python:
    class Quest(object):
        def __init__(self, id, title, category, desc, steps, reward_text="None"):
            self.id = id
            self.title = title
            self.category = category  # "Main Quest" or "Side Quest"
            self.desc = desc
            self.steps = steps        # List of objective strings
            self.reward_text = reward_text
            
            # Runtime states
            self.status = "LOCKED"    # "LOCKED", "ACTIVE", "COMPLETED", "FAILED"
            self.completed_indices = set()

        @property
        def current_step(self):
            """
            Dynamically returns the first incomplete step index.
            Used for rendering the [[►]] active objective marker in the UI.
            """
            for idx in range(len(self.steps)):
                if idx not in self.completed_indices:
                    return idx
            return len(self.steps)

        def is_step_completed(self, step_index):
            """Helper check for UI rendering and story branching."""
            return step_index in self.completed_indices

        def start(self):
            if self.status == "LOCKED":
                self.status = "ACTIVE"
                self.completed_indices = set()
                if hasattr(store, "notify_event"):
                    store.notify_event(f"New {self.category}: {self.title}")

        def complete_step(self, step_index):
            """Completes a specific step index (supports out-of-order execution)."""
            if self.status == "ACTIVE" and 0 <= step_index < len(self.steps):
                if step_index not in self.completed_indices:
                    self.completed_indices.add(step_index)
                    
                    # If all steps are finished, mark quest COMPLETED
                    if len(self.completed_indices) >= len(self.steps):
                        self.status = "COMPLETED"
                        if hasattr(store, "notify_event"):
                            store.notify_event(f"Completed: {self.title}")
                    else:
                        if hasattr(store, "notify_event"):
                            store.notify_event(f"Updated: {self.title}")

        def advance(self):
            """Advances the next remaining incomplete step sequentially."""
            if self.status == "ACTIVE":
                next_step = self.current_step
                if next_step < len(self.steps):
                    self.complete_step(next_step)

        def fail(self):
            if self.status == "ACTIVE":
                self.status = "FAILED"
                if hasattr(store, "notify_event"):
                    store.notify_event(f"Failed: {self.title}")

        def complete(self):
            """Immediately marks all steps as completed."""
            if self.status in ["LOCKED", "ACTIVE"]:
                self.status = "COMPLETED"
                self.completed_indices = set(range(len(self.steps)))
                if hasattr(store, "notify_event"):
                    store.notify_event(f"Completed: {self.title}")


    class QuestManager(object):
        def __init__(self):
            self.quests = {}

        def register(self, quest_obj):
            self.quests[quest_obj.id] = quest_obj

        def start(self, quest_id):
            if quest_id in self.quests:
                self.quests[quest_id].start()

        def advance(self, quest_id):
            if quest_id in self.quests:
                self.quests[quest_id].advance()

        def complete_step(self, quest_id, step_index):
            if quest_id in self.quests:
                self.quests[quest_id].complete_step(step_index)

        def fail(self, quest_id):
            if quest_id in self.quests:
                self.quests[quest_id].fail()

        def get_by_status(self, status):
            return [q for q in self.quests.values() if q.status == status]

        def complete(self, quest_id):
            """Convenience wrapper to immediately complete a quest by ID."""
            if quest_id in self.quests:
                self.quests[quest_id].complete()


# Created with default (not init python) so quest progress is stored in save files
default quest_mgr = QuestManager()


# =========================================================
# 2. QUESTS PAGE OF THE PLANNER
# =========================================================
# The planner itself (tabs, fonts, colours) is in planner_ui.rpy.

screen quest_log_screen():
    tag menu

    # P or Q closes the page again, just like Escape
    key "K_p" action Return()
    key "K_q" action Return()
    key "shift_K_q" action Return()

    # The quest the player clicked on
    default selected_quest_id = None

    $ active_quests = quest_mgr.get_by_status("ACTIVE")
    $ completed_quests = quest_mgr.get_by_status("COMPLETED")

    # Until the player clicks one, show the first active (or finished) quest
    $ shown = quest_mgr.quests.get(selected_quest_id) or next(iter(active_quests + completed_quests), None)

    use game_menu(_("Quests")):

        # Left page: the list of quests
        fixed:
            style "planner_left"

            viewport:
                style_prefix "planner"
                mousewheel True
                draggable True

                vbox:
                    xsize 600

                    for heading, quests, nothing in (
                        (_("To do"), active_quests, _("Nothing to do right now")),
                        (_("Finished"), completed_quests, _("Nothing finished yet")),
                    ):
                        text heading style "planner_small"
                        null height 8

                        if not quests:
                            text nothing style "planner_hand" color planner.grey xoffset 20

                        for q in quests:
                            button:
                                style "planner_list_button"
                                action SetScreenVariable("selected_quest_id", q.id)
                                selected (q is shown)
                                text q.title style "planner_list_button_text"
                            add Solid(planner.rule) xysize (600, 2)

                        null height 34

        # Right page: the chosen quest
        if shown:
            fixed:
                style "planner_right"

                viewport:
                    mousewheel True
                    draggable True

                    vbox:
                        xsize 600

                        text shown.category style "planner_small"
                        text shown.title style "planner_heading"
                        null height 14
                        text shown.desc style "planner_text"
                        null height 24

                        for idx, step_text in enumerate(shown.steps):
                            $ step_done = shown.status == "COMPLETED" or shown.is_step_completed(idx)

                            hbox:
                                yminimum 72
                                spacing 16
                                add ("gui/planner/box_done.png" if step_done else "gui/planner/box.png") yalign 0.5
                                text step_text:
                                    style "planner_hand"
                                    yalign 0.5
                                    xmaximum 540
                                    color (planner.grey if step_done else planner.ink)
                                    strikethrough step_done
                            add Solid(planner.rule) xysize (600, 2)

                        if shown.reward_text != "None":
                            null height 34
                            text _("Reward") style "planner_small"
                            text shown.reward_text style "planner_hand"


# ==============================================================================
# QUEST MANAGER SYSTEM DOCUMENTATION & API REFERENCE
# ==============================================================================
# 
# 1. QUICK FUNCTION API REFERENCE
# ------------------------------------------------------------------------------
# Action                  | Ren'Py Python Command                          | Description
# ------------------------+------------------------------------------------+--------------------------------------------------------------
# Start / Unlock Quest    | $ quest_mgr.start("quest_id")                  | Changes state from "LOCKED" to "ACTIVE". Triggers toast notification.
# Complete Specific Step  | $ quest_mgr.complete_step("quest_id", index)   | Marks a specific step (0, 1, 2...) complete out-of-order.
# Advance Next Step       | $ quest_mgr.advance("quest_id")                | Finds the next uncompleted step and completes it sequentially.
# Complete Instantly      | $ quest_mgr.complete("quest_id")               | Instantly marks ALL steps as completed and finishes quest.
# Fail Quest              | $ quest_mgr.fail("quest_id")                   | Directly sets state to "FAILED". Triggers toast notification.
# Check Quest Status      | quest_mgr.quests["quest_id"].status            | Returns string: "LOCKED", "ACTIVE", "COMPLETED", or "FAILED".
# Check Step Finished     | quest_mgr.quests["quest_id"].is_step_completed(i)| Returns True/False if step index 'i' is finished.
# Check Active Step Index | quest_mgr.quests["quest_id"].current_step      | Returns integer index of the first incomplete step.
# 
# 
# 2. REGISTERING QUESTS (in game/quest_registry.rpy)
# ------------------------------------------------------------------------------
# Register all quests inside label init_quests in game/quest_registry.rpy:
#
# Syntax Template:
#   quest_mgr.register(Quest(
#       id="unique_quest_id",         # Unique key string
#       title="Display Title",        # Quest name in UI
#       category="Main Quest",        # "Main Quest" or "Side Quest"
#       desc="Description text.",     # Quest details text
#       steps=[                       # List of step strings (0-indexed)
#           "Talk to Allenna",        # Step Index 0
#           "Talk to Celeste",        # Step Index 1
#           "Go to Class"             # Step Index 2
#       ],
#       reward_text="Optional Reward" # Text displayed in REWARD section
#   ))
#
#
# 3. WORKFLOW EXAMPLES IN SCRIPT FILES (.rpy)
# ------------------------------------------------------------------------------
# --- Example A: Starting a Main Quest ---
#   label ch3_start:
#       $ quest_mgr.start("main_courtyard")
#
# --- Example B: Out-of-Order Step Completion ---
#   # Player talks to Celeste FIRST (Step Index 1)
#   $ quest_mgr.complete_step("main_courtyard", 1)
#   
#   # Player talks to Allenna SECOND (Step Index 0)
#   $ quest_mgr.complete_step("main_courtyard", 0)
#
# --- Example C: Advancing Objectives Sequentially ---
#   $ quest_mgr.advance("main_courtyard") # Completes next remaining incomplete step
#
# --- Example D: Instant Quest Completion ---
#   $ quest_mgr.complete("side_allenna_snack") # Marks all steps finished instantly
#
# --- Example E: Conditional Dialogue Branching ---
#   if quest_mgr.quests["main_courtyard"].is_step_completed(0):
#       player "I already introduced myself to Allenna!"
#
#
# 4. CONTROLS & KEYBINDINGS
# ------------------------------------------------------------------------------
# • Hotkey        : Press "P" (or "Q") during gameplay, then click the "Quests" tab.
# • Planner button: Click "Planner (P)" at the top left of the screen, then the "Quests" tab.
# • Pause Menu    : Access "Quests" from the planner tabs in any menu.
# • Dismiss       : Press "P", "Q", "Esc", or click "Back to game".
# ==============================================================================