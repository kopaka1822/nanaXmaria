################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language "unicode"

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")
    background Frame("gui/button_bg.png", 65, 0)
    selected_background Frame(DynamicImage("gui/button_[persistent.frame_character]_fg.png"), 65, 0)
    foreground None
    hover_foreground Frame(DynamicImage("gui/button_[persistent.frame_character]_fg.png"), 65, 0)
    insensitive_foreground None
    selected_idle_foreground None
    selected_hover_foreground Frame(DynamicImage("gui/button_[persistent.frame_character]_fg.png"), 65, 0)
    selected_insensitive_foreground None

style gui_button is button

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5
    xalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar_outline_filled.png", 12, 12)
    right_bar Frame("gui/bar_outline.png", 12, 12)
    left_gutter 12
    right_gutter 12

style vbar:
    xsize gui.bar_size
    top_bar Frame(Transform("gui/bar_outline_filled.png", rotate=90, rotate_pad=False), 12, 12)
    bottom_bar Frame(Transform("gui/bar_outline.png", rotate=90, rotate_pad=False), 12, 12)
    top_gutter 12
    bottom_gutter 12

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/bar_outline.png", 12, 12)
    thumb Frame("gui/bar_inside_outlined.png", 12, 12)
    left_gutter 8
    right_gutter 8

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame(Transform("gui/bar_outline.png", rotate=90, rotate_pad=False), 12, 12)
    thumb Frame(Transform("gui/bar_inside_outlined.png", rotate=90, rotate_pad=False), 12, 12)
    top_gutter 8
    bottom_gutter 8

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/bar_outline.png", 12, 12)
    thumb Frame("gui/bar_inside_outlined.png", 12, 12)
    left_gutter 8
    right_gutter 8

style vslider:
    xsize gui.slider_size
    base_bar Frame(Transform("gui/bar_outline.png", rotate=90, rotate_pad=False), 12, 12)
    thumb Frame(Transform("gui/bar_inside_outlined.png", rotate=90, rotate_pad=False), 12, 12)
    top_gutter 8
    bottom_gutter 8


define gui.character_frame = Frame(
    Composite(
        (300, 300),
        (0, 0), "gui/frame_background.png",
        (0, 0), DynamicImage("gui/frame_[persistent.frame_character]_fg.png")
    ),
    45, 45
)

style frame:
    padding (45, 45, 45, 45)
    background gui.character_frame

style gui_frame is frame


################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"
        xpos gui.dialoguebox_xpos

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    ## If there's a side image, display it above the text.
    add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.0
    xsize gui.dialoguebox_width
    ypos gui.bottom_ui_ypos
    ysize gui.bottom_ui_ysize

    background gui.character_frame

style namebox:
    xpos 50
    xanchor gui.name_xalign
    ypos 10

    padding (5, 5, 5, 5)

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    zorder 175
    style_prefix "choice"

    vbox:
        style "vbox"
        xalign 0.5
        ypos 405
        yanchor 0.5
        spacing 33

        for i in items:
            textbutton i.caption action i.action


style choice_button is gui_button:
    xsize 1185

style choice_button_text is button_text:
    xalign 0.5
    text_align 0.5
    textalign 0.5


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    key "game_menu" action ShowMenu("history")

    if quick_menu:

        frame:
            style_prefix "quick"
            style "quick_menu"

            grid 2 5:
                xalign 0.5
                yalign 0.5
                xspacing 0
                yspacing 0

                textbutton _("Back") action Rollback()
                textbutton _("Auto") action Preference("auto-forward", "toggle")
                textbutton _("Q.Save") action QuickSave()
                textbutton _("Q.Load") action QuickLoad()
                textbutton _("Save") action ShowMenu("save")
                textbutton _("Load") action ShowMenu("load")
                textbutton _("History") action ShowMenu("history")
                textbutton _("Skip") action Skip()
                textbutton _("Settings") action ShowMenu("settings")
                textbutton _("Menu") action MainMenu(confirm=True)


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is frame

style quick_menu:
    xalign 1.0
    ypos gui.bottom_ui_ypos
    xsize 350
    ysize gui.bottom_ui_ysize
    padding (45, 45, 45, 45)
    background gui.character_frame

style quick_button is gui_button:
    xsize 140
    ysize 50
    background None
    hover_background Frame("gui/bar_outline.png", 12, 12)
    insensitive_background None
    selected_idle_background Frame("gui/bar_outline.png", 12, 12)
    selected_hover_background Frame("gui/bar_outline.png", 12, 12)
    selected_insensitive_background None
    foreground None
    hover_foreground None
    insensitive_foreground None
    selected_idle_foreground None
    selected_hover_foreground None
    selected_insensitive_foreground None

################################################################################
## Main and Game Menu Screens
################################################################################

## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu
define gui.title_text_size = 120
define gui.subtitle_text_size = 60
define gui.separator = Frame("gui/line.png", 8, 0)
define gui.vseparator = Frame(Transform("gui/line.png", rotate=90, rotate_pad=False), 0, 8)

transform start_noise_transform:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 4.0
    xtile 3
    xoffset -1920
    linear 300.0 xoffset 0
    repeat

transform menu_moon_transform:
    anchor (0.5, 0.5)
    pos (0.2, 0.4)
    zoom 0.5

transform menu_nana_transform:
    anchor (0.5, 0.5)
    pos (0.7, 0.7)
    zoom 0.5

transform chapel_window_left_pos:
    anchor (0.5, 0.5)
    pos (0.17, 0.53)

transform chapel_window_right_pos:
    anchor (0.5, 0.5)
    pos (0.83, 0.53)

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    add Solid("#000000") # black bg

    if persistent.frame_character == "nana":
        add "images/stars.png"
        add "images/star_noise.png" at start_noise_transform
        add "images/moon.png" at menu_moon_transform
        add "nana_fly nana_fly_idle" at menu_nana_transform
    
    # if persistent.frame_character == "maria":
    #     add "chapel_window idle" at chapel_window_left_pos
    #     add "chapel_window idle" at chapel_window_right_pos

    # title
    vbox:
        xalign 0.5
        yalign 0.12

        # line at top
        add gui.separator xsize 860 ysize 8 xalign 0.5
        # title
        text "Nana X Maria":
            style "main_menu_text"
            properties gui.text_properties("title")
            xalign 0.5

    # subtitle
    hbox:
        xalign 0.5
        yalign 0.27
        spacing 24

        add gui.separator xsize 160 ysize 8 yalign 0.6

        text "Intertwined Fate":
            style "main_menu_text"
            properties gui.text_properties("subtitle")
            yalign 0.5

        add gui.separator xsize 160 ysize 8 yalign 0.6

    # menu buttons
    vbox:
        style_prefix "menu"
        xalign 0.5
        yalign 0.65
        spacing 20

        textbutton _("New Game") action Start()
        textbutton _("Load Game") action ShowMenu("load")
        textbutton _("Settings") action ShowMenu("settings")
        textbutton _("Gallery") action Notify(_("Coming Soon"))

        if not renpy.variant("mobile"):
            textbutton _("Quit") action Quit(confirm=not main_menu)

    # bottom line
    hbox:
        xalign 0.5
        yalign 0.99

        add gui.separator xsize 800 ysize 8 yalign 0.5
        add DynamicImage("gui/icon_filled_[persistent.frame_character].png") xalign 0.5 yalign 0.5
        add gui.separator xsize 800 ysize 8 yalign 0.5

    # version on bottom right. build will increase by 1 for each day after 13.12.2026
    $ version_text = "{}.{}".format(config.version, int((int(build.time) - 1797192360)/86400)) if build.time is not None else config.version
    vbox:
        xalign 0.92
        yalign 1.0
        text version_text:
            style "main_menu_text"
            properties gui.text_properties("version")
            xalign 0.5

style menu_button is gui_button
style menu_button:
    size_group "menu"
    xsize 450

## Game Menu screen ############################################################
##
## This lays out the common structure of a game menu screen. It displays the
## background, centered title, content, and return button.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    frame:
        style "empty"
        xfill True
        yfill True
        left_padding 80
        right_padding 80
        bottom_padding 120
        top_padding 180
        background None

        frame:
            style "empty"
            xfill True
            yfill True

            if scroll == "viewport":

                viewport:
                    style "gui_viewport"
                    xfill True
                    yfill True
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    side_yfill True

                    vbox:
                        spacing spacing
                        transclude

            elif scroll == "vpgrid":

                vpgrid:
                    cols 1
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    side_yfill True
                    spacing spacing
                    transclude

            else:
                transclude

    textbutton _("Return"):
        style "menu_button"

        action Return()
        xalign 0.5
        yalign 1.0
        yoffset -45

    label title:
        style "gui_label"
        xalign 0.5
        ysize 180
        text_size 75
        text_color gui.accent_color
        text_yalign 0.5
        text_xalign 0.5
        text_textalign 0.5

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


style game_menu_scrollbar is gui_vscrollbar

style game_menu_vscrollbar:
    unscrollable "hide"

## Settings screen ############################################################
##
## General options, controls, and about information are grouped into tabs.

screen settings_option_row(option_name):

    hbox:
        xalign 0.0

        # wrap the text in a dummy frame with zero padding to force a constant width blocker
        frame:
            xsize 300
            yalign 0.5
            background None
            padding (0, 0, 0, 0)

            text option_name:
                yalign 0.5
                xalign 0.0
                textalign 0.0

        transclude


screen settings_separator():

    hbox:
        xalign 0.5
        spacing 14
        null width -50
        add DynamicImage("gui/icon_filled_[persistent.frame_character].png") yalign 0.5 xalign 0.0
        add gui.separator xsize 1300 ysize 8 yalign 0.5

define gui.settings_slider_width = 600

screen settings(initial_tab="general"):

    tag menu

    default tab = initial_tab

    frame:
        style "gui_frame"
        xsize config.screen_width - 500
        ysize config.screen_height - 40
        xalign 0.5
        yalign 0.5

        vbox:
            xfill True
            yfill True
            spacing 14

            null height -60 # move to the top

            label _("Settings"):
                style "gui_label"
                xalign 0.5
                text_size 70
                text_xalign 0.5
                text_yalign 0.5

            null height -40 # move to the top
        
            add gui.separator xsize 1100 ysize 8 yalign 0.5 xalign 0.5

            hbox:
                xalign 0.5
                spacing 25

                textbutton _("General"):
                    action SetScreenVariable("tab", "general")
                    selected tab == "general"
                    style "settings_tab_button"

                textbutton _("Controls"):
                    action SetScreenVariable("tab", "controls")
                    selected tab == "controls"
                    style "settings_tab_button"

                textbutton _("About"):
                    action SetScreenVariable("tab", "about")
                    selected tab == "about"
                    style "settings_tab_button"

            null height -60 # move to the top
            use settings_separator

            null height -60 # move up
            hbox:
                xalign 0.5
                spacing 25

                null width -37 # move to the left
                add gui.vseparator xsize 8 ysize 560 yalign 0.5

                null width 50 # padding

                viewport:
                    xfill True
                    ysize config.screen_height - 450
                    xalign 0.5
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    vbox:
                        xsize config.screen_width - 780
                        xalign 0.5
                        spacing 30

                        if tab == "general":
                            use screen_tab_general
                        elif tab == "controls":
                            use screen_tab_controls
                        elif tab == "about":
                            use screen_tab_about

            null height -60 # move up
            use settings_separator

            null height -60 # move up
            textbutton _("Return"):
                style "menu_button"
                action Return()
                xalign 0.5

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


screen screen_tab_general():

    vbox:
        spacing 18

        use settings_option_row(_("Language")):        
            textbutton "English" action Language(None)
            textbutton "Deutsch" action Language("german")

        use settings_option_row(_("Music Volume")):
            bar value Preference("music volume") xsize gui.settings_slider_width

    
        use settings_option_row(_("Sound Volume")):
            hbox:
                style_prefix "slider"
                spacing 12
                bar value Preference("sound volume") xsize gui.settings_slider_width
                if config.sample_sound:
                    textbutton _("Test") action Play("sound", config.sample_sound) xsize 90

    
        use settings_option_row(_("Voice Volume")):
            hbox:
                style_prefix "slider"
                spacing 12
                bar value Preference("voice volume") xsize gui.settings_slider_width
                if config.sample_voice:
                    textbutton _("Test") action Play("voice", config.sample_voice) xsize 90

        if renpy.variant("pc") or renpy.variant("web"):

            use settings_option_row(_("Display")):
                hbox:
                    spacing 12
                    textbutton _("Window") action Preference("display", "window")
                    textbutton _("Fullscreen") action Preference("display", "fullscreen")

        use settings_option_row(_("Text Speed")):
            bar value Preference("text speed") xsize gui.settings_slider_width

        use settings_option_row(_("Auto-Forward Time")):
            bar value Preference("auto-forward time") xsize gui.settings_slider_width

        use settings_option_row(_("Skip")):
            textbutton _("Unseen Text") action Preference("skip", "toggle")
        use settings_option_row(_("")): # continue of skip
            textbutton _("After Choices") action Preference("after choices", "toggle")      
        use settings_option_row(_("")): # continue of skip
            textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

        

screen settings_headline(headline_text):
    hbox:
        spacing 20
        text headline_text:
            style "settings_section_heading"
        add gui.separator ysize 8 yalign 0.63

screen screen_tab_controls():

    vbox:
        spacing 18

        # only show mouse and keyboard if on a pc
        if renpy.variant("pc"):            
            use settings_headline(_("Mouse"))
            use mouse_help
            use settings_headline(_("Keyboard"))
            use keyboard_help

        use settings_headline(_("Gamepad"))
        use gamepad_help


screen screen_tab_about():

    vbox:
        spacing 18
        use settings_headline("Credits")

        use settings_option_row("Director"):
            text "Kopaka - {a=https://kopaka1822.itch.io/}itch.io{/a}"

        use settings_option_row("Art"):
            text "Kopaka and CoolTurtle"

        use settings_option_row("Music"):
            text "Kevin MacLeod - {a=https://incompetech.com/}Incompetech{/a}"

        use settings_option_row("Sound"):
            text "Kopaka"

        use settings_headline("Testers")
        text "Lacey"
        text "Nomander"
        text "Cerulion"
        text "Gabriel"
        # use settings_headline(_("Dice Roll, Ability and Skill System:"))

        use settings_headline("Legal")

        text "Powered by {a=https://www.live2d.com/en/}Live2D{/a} Cubism."
        text "This work includes material from the System Reference Document 5.2.1 (\"SRD 5.2.1\") by Wizards of the Coast LLC, available at {a=https://www.dndbeyond.com/srd}https://www.dndbeyond.com/srd{/a}. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at {a=https://creativecommons.org/licenses/by/4.0/}https://creativecommons.org/licenses/by/4.0/ legalcode{/a}."
        text "Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n[renpy.license!t]"


style settings_tab_button is menu_button:
    xsize 300
    ysize 70

style settings_tab_button_text is menu_button_text

style settings_section_heading is gui_label_text:
    size gui.label_text_size + 6
    # bold True
    xalign 0.0
    textalign 0.0

## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    on "show" action FilePage(1)

    frame:
        style "gui_frame"
        xsize int((config.screen_width - 100) * 0.8)
        ysize config.screen_height - 40
        xalign 0.5
        yalign 0.5

        vbox:
            xfill True
            yfill True
            spacing 14

            null height -60 # move to the top

            label title:
                style "gui_label"
                xalign 0.5
                text_size 70
                text_xalign 0.5
                text_yalign 0.5

            null height -40 # move to the top
            add gui.separator xsize 1100 ysize 8 yalign 0.5 xalign 0.5

            # Buttons to access other pages.
            hbox:
                xalign 0.5
                spacing 25

                textbutton _("Auto"):
                    action FilePage("auto")
                    selected FileCurrentPage() == "auto"
                    style "settings_tab_button"

                textbutton _("Quick"):
                    action FilePage("quick")
                    selected FileCurrentPage() == "quick"
                    style "settings_tab_button"

                textbutton _("Default"):
                    action FilePage(1)
                    selected FileCurrentPage() != "auto" and FileCurrentPage() != "quick"
                    style "settings_tab_button"

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            style "settings_tab_button"
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            style "settings_tab_button"
            null height -40 # move to the top
            add gui.separator xsize 1300 ysize 8 yalign 0.5
            #null height -60 # move up
            viewport:
                xfill True
                ysize config.screen_height - 500
                xalign 0.5
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                side_yfill True

                grid gui.file_slot_cols gui.file_slot_rows:
                    style_prefix "slot"
                    xalign 0.5
                    spacing 15

                    for i in range(gui.file_slot_cols * gui.file_slot_rows):
                        $ slot = i + 1

                        button:
                            action FileAction(slot)

                            has vbox

                            add FileScreenshot(slot) xalign 0.5

                            text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                                style "slot_button_text"

                            text FileSaveName(slot):
                                style "slot_button_text"

                            key "save_delete" action FileDelete(slot)

            

            add gui.separator xsize 1100 ysize 8 yalign 0.5 xalign 0.5

            textbutton _("Return"):
                style "menu_button"
                action Return()
                xalign 0.5

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


style slot_button is quick_button
style slot_button_text is gui_button_text
style slot_button_text:
    size 24
    xalign 0.5
    textalign 0.5

style slot_button:
    xsize 414
    ysize 260
    padding (15, 8, 15, 8)
    background Frame("gui/bar_outline.png", 12, 12)

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style slider_slider:
    xsize 525

style slider_button:
    yalign 0.5
    left_margin 15

style slider_vbox:
    xsize 675


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    add Solid("#000000DD") # darken background

    frame:
        style "gui_frame"
        xsize config.screen_width - 500
        ysize config.screen_height - 40
        xalign 0.5
        yalign 0.5

        vbox:
            xfill True
            yfill True
            spacing 14

            null height -60 # move to the top

            label _("History"):
                style "gui_label"
                xalign 0.5
                text_size 70
                text_xalign 0.5
                text_yalign 0.5

            add gui.separator xsize 1100 ysize 8 yalign 0.5 xalign 0.5

            viewport:
                xfill True
                ysize config.screen_height - 300
                yinitial 1.0
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                side_yfill True

                vbox:
                    style_prefix "history"

                    for h in _history_list:

                        window:

                            ## This lays things out properly if history_height is None.
                            has fixed:
                                yfit True

                            if h.who:

                                label h.who + ":":
                                    style "history_name"
                                    substitute False

                                    ## Take the color of the who text from the Character, if
                                    ## set.
                                    if "color" in h.who_args:
                                        text_color h.who_args["color"]

                            $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                            if h.who:
                                text what:
                                    substitute False
                            else:
                                text what:
                                    style "history_text_no_sayer"
                                    substitute False

                    if not _history_list:
                        label _("The dialogue history is empty.")

            add gui.separator xsize 1100 ysize 8 yalign 0.5 xalign 0.5

            textbutton _("Return"):
                style "menu_button"
                action Return()
                xalign 0.5

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos 233
    xanchor 1.0
    ypos 0
    xsize 233

style history_name_text:
    min_width 233
    textalign 1.0

style history_text:
    xpos 255
    ypos 3
    xanchor 0.0
    xsize 1000
    min_width 1000
    textalign 0.0
    layout ("subtitle" if 0.0 else "tex")

style history_text_no_sayer is history_text:
    xpos 150
    xsize 1100
    min_width 1100
    color gui.history_unspeaking_text_color

style history_label:
    xfill True

style history_label_text:
    xalign 0.5

screen keyboard_help():

    use settings_option_row("S"):
        text _("Takes a screenshot.")

    use settings_option_row("H"):
        text _("Hides the user interface.")

    use settings_option_row(_("Enter")):
        text _("Advances dialogue and activates the interface.")

    use settings_option_row(_("Space")):
        text _("Advances dialogue without selecting choices.")

    use settings_option_row(_("Arrow Keys")):
        text _("Navigate the interface.")

    use settings_option_row(_("Escape")):
        text _("Opens dialogue history.")

    use settings_option_row(_("Page Up")):
        text _("Rolls back to earlier dialogue.")

    use settings_option_row(_("Page Down")):
        text _("Rolls forward to later dialogue.")

    use settings_option_row("Shift+A"):
        text _("Opens the accessibility menu.")


screen mouse_help():

    use settings_option_row(_("Left Click")):
        text _("Advances dialogue and activates the interface.")

    use settings_option_row(_("Middle Click")):
        text _("Hides the user interface.")

    use settings_option_row(_("Right Click")):
        text _("Opens dialogue history.")


screen gamepad_help():

    use settings_option_row(_("Right Trigger\nA/Bottom Button")):
        text _("Advances dialogue and activates the interface.")

    use settings_option_row(_("Left Trigger\nLeft Shoulder")):
        text _("Rolls back to earlier dialogue.")

    use settings_option_row(_("Right Shoulder")):
        text _("Rolls forward to later dialogue.")

    use settings_option_row(_("D-Pad, Sticks")):
        text _("Navigate the interface.")

    use settings_option_row(_("Start, Guide, B/Right Button")):
        text _("Opens dialogue history.")

    use settings_option_row(_("Y/Top Button")):
        text _("Hides the user interface.")

    if GamepadExists():
        use settings_option_row(_("Calibration")):
            textbutton _("Calibrate") action GamepadCalibrate()


################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add Solid("#00000099") # darken background

    frame:
        style "gui_frame"
        xalign .5
        yalign .5

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "gui_prompt"
                xalign 0.5
                text_textalign 0.5
                text_layout "subtitle"

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_button is gui_button:
    xsize 200

style confirm_button_text is gui_button_text


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:
        style "empty"
        ypos 15
        padding (24, 8, 75, 8)

        hbox:
            spacing 9

            text _("Skipping")

            text "▸" at delayed_blink(0.0, 1.0):
                font "DejaVuSans.ttf"
            text "▸" at delayed_blink(0.2, 1.0):
                font "DejaVuSans.ttf"
            text "▸" at delayed_blink(0.4, 1.0):
                font "DejaVuSans.ttf"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_text is gui_text
style skip_triangle is skip_text

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    font "DejaVuSans.ttf"

## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        style "empty"
        ypos 68
        background Frame("gui/notify.png", gui.notify_frame_borders, tile=False)
        padding gui.notify_frame_borders.padding

        text "[message!tq]":
            style "gui_text"
            properties gui.text_properties("notify")

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


