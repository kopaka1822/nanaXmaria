################################################################################
## Initialization
################################################################################

## The init offset statement causes the initialization statements in this file
## to run before init statements in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1920, 1080)

    # remove mouse wheel from rollback (its annoying in the browser)
    config.keymap['rollback'] = ['any_K_PAGEUP', 'any_KP_PAGEUP', 'K_AC_BACK']
    config.keymap['rollforward'] = ['any_K_PAGEDOWN', 'any_KP_PAGEDOWN']
    # remove skip shortcut from ctrl key
    config.keymap['skip'] = []
    # remove skip toggle from TAB key
    config.keymap['toggle_skip'] = []
    # remove self voicing from V
    config.keymap['self_voicing'] = []

default persistent.frame_character = "maria"

## Enable checks for invalid or unstable properties in screens or transforms
define config.check_conflicting_properties = True


################################################################################
## GUI Configuration Variables
################################################################################


## Colors ######################################################################
##
## The colors of text in the interface.

## An accent color used throughout the interface to label and highlight text.
define gui.accent_color = '#eeeeee'

## The color used for dialogue history entries without a speaker.
define gui.history_unspeaking_text_color = '#cccccc'

## The color used for a text button when it is neither selected nor hovered.
define gui.idle_color = '#eeeeee'

## The color that is used for buttons and bars that are hovered.
define gui.hover_color = '#eeeeee'

## The color used for a text button when it is selected but not focused. A
## button is selected if it is the current screen or preference value.
define gui.selected_color = '#eeeeee'

## The color used for a text button when it cannot be selected.
define gui.insensitive_color = '#8888887f'
define gui.ability_bonus_color = '#aaaaaa'
define gui.ability_highlight_color = '#ffff66'

## Colors used for the portions of bars that are not filled in. These are not
## used directly, but are used when re-generating bar image files.
define gui.muted_color = '#4b4b4b'
define gui.hover_muted_color = '#727272'

## The colors used for dialogue and menu choice text.
define gui.text_color = '#eeeeee'
define gui.interface_text_color = '#eeeeee'


## Fonts and Font Sizes ########################################################

## The font used for in-game text.
# define gui.text_font = "Literata-Regular.ttf"
# define gui.name_text_font = "Literata-SemiBold.ttf"
# define gui.interface_text_font = "Literata-Regular.ttf"
define gui.text_font = "EBGaramond-Regular.ttf"
define gui.name_text_font = "EBGaramond-SemiBold.ttf"
define gui.interface_text_font = "EBGaramond-Regular.ttf"

## The size of normal dialogue text.
define gui.text_size = 33

## The size of character names.
define gui.name_text_size = 45

## The size of text in the game's user interface.
define gui.interface_text_size = 33

## The size of labels in the game's user interface.
define gui.label_text_size = 36

## The size of text on the notify screen.
define gui.notify_text_size = 24


## Dialogue ####################################################################

# outer box
define gui.dialoguebox_xpos = 280
define gui.dialoguebox_width = 1280
define gui.bottom_ui_ypos = 790
define gui.bottom_ui_ysize = 290
# Namebox
define gui.name_xalign = 0.0 # left aligned name
# dialogue text box
define gui.dialogue_xpos = 70
define gui.dialogue_width = 1180
define gui.dialogue_ypos = 75
define gui.dialogue_text_xalign = 0.0

## Buttons #####################################################################
##
## These variables, along with the image files in gui/button, control aspects of
## how buttons are displayed.

## The borders on each side of the button, in left, top, right, bottom order.
define gui.button_borders = Borders(65, 15, 65, 15)

## If True, the background image will be tiled. If False, the background image
## will be linearly scaled.
define gui.button_tile = False

## The font used by the button.
define gui.button_text_font = gui.interface_text_font

## The size of the text used by the button.
define gui.button_text_size = gui.interface_text_size

## The color of button text in various states.
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

## The horizontal alignment of the button text. (0.0 is left, 0.5 is center, 1.0
## is right).
define gui.button_text_xalign = 0.0

define gui.button_idle_image = Frame("gui/button_idle_background.png", 65, 0)
define gui.button_selected_image = Frame("gui/button_selected_background.png", 65, 0)


## File Slot Buttons ###########################################################
##
## A file slot button is a special kind of button. It contains a thumbnail
## image, and text describing the contents of the save slot. A save slot uses
## image files in gui/button, like the other kinds of buttons.

## The width and height of thumbnails used by the save slots.
define config.thumbnail_width = 384
define config.thumbnail_height = 216

## The number of columns and rows in the grid of save slots.
define gui.file_slot_cols = 3
define gui.file_slot_rows = 30 # setting this to higher values will break the design of the vscrollbar thumb


## Positioning and Spacing #####################################################
##
## These variables control the positioning and spacing of various user interface
## elements.

## Controls the amount of spacing between preferences.
define gui.pref_spacing = 15

## Controls the amount of spacing between preference buttons.
define gui.pref_button_spacing = 0

## Frames ######################################################################
##
## These variables control the look of frames that can contain user interface
## components when an overlay or window is not present.

## The frame that is used as part of the notify screen.
define gui.notify_frame_borders = Borders(24, 8, 60, 8)


## Bars, Scrollbars, and Sliders ###############################################
##
## These control the look and size of bars, scrollbars, and sliders.
##
## The default GUI only uses sliders and vertical scrollbars. All of the other
## bars are only used in creator-written screens.

## The height of horizontal bars, scrollbars, and sliders. The width of vertical
## bars, scrollbars, and sliders.
define gui.bar_size = 60
define gui.scrollbar_size = 60
define gui.slider_size = 60

## True if bar images should be tiled. False if they should be linearly scaled.
define gui.bar_tile = False
define gui.slider_tile = False


## History #####################################################################
##
## The history screen displays dialogue that the player has already dismissed.

## The number of blocks of dialogue history Ren'Py will keep.
define config.history_length = 250

## The height of a history screen entry, or None to make the height variable at
## the cost of performance.
define gui.history_height = None
