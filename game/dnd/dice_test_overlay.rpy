transform test_popup_fade:
    alpha 0.0
    linear 0.1 alpha 1.0   # fade in over 1s
    pause 10.0
    linear 2.0 alpha 0.0   # fade out over 2s

transform test_dice_shake:
    xoffset 0
    yoffset 0
    block:
        linear 0.04 xoffset -3 yoffset 1
        linear 0.04 xoffset 3 yoffset -1
        repeat 5
    xoffset 0
    yoffset 0


screen dice_test_overlay():
    zorder 100

    frame:
        xpos 0
        ypos gui.bottom_ui_ypos
        xsize 270
        ysize gui.bottom_ui_ysize
        padding (45, 45)
        background gui.character_frame

init python:
    config.overlay_screens.append("dice_test_overlay")

screen test_result_popup(skill_name, test_result, success, roll_value, roll_ratio, bonus_tooltip=""):
    zorder 110
    modal False

    if success:
        on "show" action Play("uisound", "sfx/roll_success.ogg")
    else:
        on "show" action Play("uisound", "sfx/roll_failed.ogg")

    $ result_color = "#00ff00" if success else "#ff4444"

    fixed:
        at test_popup_fade
        xpos 0
        ypos gui.bottom_ui_ypos
        xsize 270
        ysize gui.bottom_ui_ysize

        vbox:
            xalign 0.5
            yalign 0.70
            spacing 3

            fixed:
                at test_dice_shake
                xysize (80, 80)
                xalign 0.5

                add "images/dice_template.png":
                    xalign 0.5
                    yalign 0.5
                    zoom 0.25

                text str(roll_value):
                    xalign 0.5
                    yalign 0.58
                    color "#dddddd"
                    size 26
                    bold True

            null height 10

            text "[skill_name!t]":
                xalign 0.5
                text_align 0.5
                color result_color

            null height -20 # move text up a bit
            text "[test_result!t]":
                xalign 0.5
                text_align 0.5
                color result_color

            hbox:
                xalign 0.5
                yalign 0.99

                add gui.separator xsize 80 ysize 8 yalign 0.5
                add DynamicImage("gui/icon_filled_[persistent.frame_character].png") xalign 0.5 yalign 0.5 zoom 0.5
                add gui.separator xsize 80 ysize 8 yalign 0.5

            textbutton "[roll_ratio]":
                xalign 0.5
                style "cs_label_button"
                text_size 24
                text_bold True
                text_color "#dddddd"
                action NullAction()
                tooltip bonus_tooltip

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
                    color "#dddddd"

    timer 12.0 action Hide("test_result_popup")