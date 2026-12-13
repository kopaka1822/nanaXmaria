# This file display the character sheet overlay for the active player, which should be stored in the "player" variable
default show_character_sheet_overlay = False

define gui.sheet_text_size = 26

screen character_sheet_overlay():
    zorder 90
    if show_character_sheet_overlay:
        frame:
            style "gui_frame"
            xpos 0
            ypos 0
            xminimum 270

            vbox:
                spacing 4

                null height -40
                text _(player.get_name()):
                    style "cs_header"
                    xalign 0.5
                    size 35

                for ability_handle in ABILITIES:
                    $ ability_is_hl = cs_is_ability_highlighted(player.get_name(), ability_handle)
                    $ ability_label_color = gui.ability_highlight_color if ability_is_hl else gui.text_color
                    $ ability_value_color = gui.ability_highlight_color if ability_is_hl else gui.text_color
                    $ ability_bonus_color = gui.ability_highlight_color if ability_is_hl else gui.ability_bonus_color

                    hbox:
                        spacing 10

                        textbutton get_ability_short_display(ability_handle):
                            style "cs_label_button"
                            text_style "cs_label"
                            text_color ability_label_color
                            action NullAction()
                            tooltip get_ability_description(ability_handle)

                        text str(player.get_effective_ability_level(ability_handle)):
                            style "cs_ability_value"
                            color ability_value_color

                        textbutton "({:+d})".format(player.get_effective_ability_bonus(ability_handle)):
                            style "cs_bonus_button"
                            text_style "cs_bonus"
                            text_color ability_bonus_color
                            action NullAction()
                            tooltip force_translate(_("{bonus:+d} for all {ability} rolls.")).format(
                                bonus=player.get_effective_ability_bonus(ability_handle),
                                ability=get_ability_display(ability_handle)
                            )
                    null height -10 # move entries closer together

                python:
                    active_skills = [s for s in SKILLS if player.get_effective_skill_level(s) != 0]

                if active_skills:
                    null height 14
                    text _("Skills") style "cs_header"
                    for skill_handle in active_skills:
                        $ skill_is_hl = cs_is_skill_highlighted(player.get_name(), skill_handle)
                        $ skill_label_color = gui.ability_highlight_color if skill_is_hl else gui.text_color
                        $ skill_value_color = gui.ability_highlight_color if skill_is_hl else gui.text_color

                        hbox:
                            spacing 14

                            textbutton get_skill_display(skill_handle):
                                style "cs_label_button"
                                text_style "cs_label"
                                text_color skill_label_color
                                action NullAction()
                                tooltip get_skill_description(skill_handle)

                            textbutton force_translate(_("LV {lv}")).format(lv=player.get_effective_skill_level(skill_handle)):
                                style "cs_bonus_button"
                                text_style "cs_value"
                                text_color skill_value_color
                                action NullAction()
                                tooltip force_translate(_("{total:+d} for all {skill} rolls.\n   {base:+d} from {ability}\n   {skill_mod:+d} from {skill_name}")).format(
                                    total=player.get_effective_ability_bonus(get_skill_base_ability(skill_handle)) + player.get_effective_skill_level(skill_handle),
                                    skill=get_skill_display(skill_handle),
                                    base=player.get_effective_ability_bonus(get_skill_base_ability(skill_handle)),
                                    ability=get_ability_display(get_skill_base_ability(skill_handle)),
                                    skill_mod=player.get_effective_skill_level(skill_handle),
                                    skill_name=get_skill_display(skill_handle)
                                )

    $ tooltip = GetTooltip()

    if tooltip:
        nearrect:
            focus "tooltip"
            prefer_top True

            frame:
                xalign 0.5
                xmaximum 500
                background Frame(Solid("#1e1e1ee6"), 6, 6)
                padding (14, 10)

                text tooltip:
                    size 22
                    color gui.text_color

style cs_header:
    color gui.text_color
    bold True

style cs_label:
    size gui.sheet_text_size
    min_width 70

style cs_value:
    size gui.sheet_text_size
    min_width 30
    bold True

style cs_bonus:
    size gui.sheet_text_size

style cs_ability_value:
    size gui.sheet_text_size
    textalign 1.0
    min_width 30
    bold True

style cs_label_button:
    background None
    hover_background None
    insensitive_background None
    selected_idle_background None
    selected_hover_background None
    selected_insensitive_background None
    foreground None
    xpadding 0
    ypadding 0
    left_padding 0
    right_padding 0
    top_padding 0
    bottom_padding 0

style cs_bonus_button:
    background None
    hover_background None
    insensitive_background None
    selected_idle_background None
    selected_hover_background None
    selected_insensitive_background None
    foreground None
    xpadding 0
    ypadding 0
    left_padding 0
    right_padding 0
    top_padding 0
    bottom_padding 0

# for auto highlighting in the character sheet: tells when to stop highlighting abilities/skills after a test is performed
default cs_highlight_player = None # name of the player whose abilities/skills should be highlighted
default cs_highlight_ability = None
default cs_highlight_ability_until = 0.0
default cs_highlight_skill = None
default cs_highlight_skill_until = 0.0

init python:
    import time

    # Hook overlay into say and choice screens via config
    config.overlay_screens.append("character_sheet_overlay")

    # marks ability and clears skill highlight
    def cs_mark_ability_highlight(player_name, ability_handle, duration=5.0):
        # Overwrite any previous ability highlight with this one and set expiry.
        store.cs_highlight_player = player_name
        store.cs_highlight_ability = ability_handle
        store.cs_highlight_ability_until = time.time() + duration
        store.cs_highlight_skill = None  # Clear any skill highlight since we're now highlighting an ability.
        renpy.restart_interaction()

    # marks base ability and skill highlight
    def cs_mark_skill_highlight(player_name, skill_handle, duration=5.0):
        # Overwrite any previous skill highlight with this one and set expiry.
        store.cs_highlight_player = player_name
        store.cs_highlight_skill = skill_handle
        store.cs_highlight_skill_until = time.time() + duration
        # highlight base ability of the skill as well
        base_ability = get_skill_base_ability(skill_handle)
        store.cs_highlight_ability = base_ability
        store.cs_highlight_ability_until = store.cs_highlight_skill_until
        renpy.restart_interaction()

    def cs_is_ability_highlighted(player_name, ability_handle):
        if store.cs_highlight_player != player_name: return False
        return (store.cs_highlight_ability == ability_handle and
                store.cs_highlight_ability_until > time.time())

    def cs_is_skill_highlighted(player_name, skill_handle):
        if store.cs_highlight_player != player_name: return False
        return (store.cs_highlight_skill == skill_handle and
                store.cs_highlight_skill_until > time.time())

