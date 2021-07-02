init offset = -2









init python:
    gui.init(960, 650)













define gui.accent_color = '#99ccff'


define gui.idle_color = '#888888'



define gui.idle_small_color = '#aaaaaa'


define gui.hover_color = '#c1e0ff'



define gui.selected_color = '#ffffff'


define gui.insensitive_color = '#8888887f'



define gui.muted_color = '#3d5166'
define gui.hover_muted_color = '#5b7a99'


define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'





define gui.text_font = "print_bold_tt.ttf"


define gui.name_text_font = "PentaGrams Malefissent.ttf"


define gui.interface_text_font = "Viking.ttf"


define gui.text_size = 19


define gui.name_text_size = 25


define gui.interface_text_size = 17


define gui.label_text_size = 20


define gui.notify_text_size = 14


define gui.title_text_size = 42





define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"








define gui.textbox_height = 155



define gui.textbox_yalign = 1.0




define gui.name_xpos = 173
define gui.name_ypos = 0



define gui.name_xalign = 0.0



define gui.namebox_width = None
define gui.namebox_height = None



define gui.namebox_borders = Borders(5, 5, 5, 5)



define gui.namebox_tile = False





define gui.dialogue_xpos = 180
define gui.dialogue_ypos = 42


define gui.dialogue_width = 620



define gui.dialogue_text_xalign = 0.0








define gui.button_width = None
define gui.button_height = None


define gui.button_borders = Borders(4, 4, 4, 4)



define gui.button_tile = False


define gui.button_text_font = gui.interface_text_font


define gui.button_text_size = gui.interface_text_size


define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color



define gui.button_text_xalign = 0.0








define gui.radio_button_borders = Borders(15, 4, 4, 4)

define gui.check_button_borders = Borders(15, 4, 4, 4)

define gui.confirm_button_text_xalign = 0.5

define gui.page_button_borders = Borders(9, 4, 9, 4)

define gui.quick_button_borders = Borders(9, 4, 9, 0)
define gui.quick_button_text_size = 12
define gui.quick_button_text_idle_color = gui.idle_small_color
define gui.quick_button_text_selected_color = gui.accent_color












define gui.choice_button_width = 250
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(50, 5, 50, 5)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#cccccc"
define gui.choice_button_text_hover_color = "#ffffff"
define gui.choice_button_text_insensitive_color = "#444444"









define gui.slot_button_width = 230
define gui.slot_button_height = 172
define gui.slot_button_borders = Borders(9, 9, 9, 9)
define gui.slot_button_text_size = 12
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color


define config.thumbnail_width = 214
define config.thumbnail_height = 120


define gui.file_slot_cols = 3
define gui.file_slot_rows = 2









define gui.navigation_xpos = 34


define gui.skip_ypos = 9


define gui.notify_ypos = 38


define gui.choice_spacing = 19


define gui.navigation_spacing = 4


define gui.pref_spacing = 9


define gui.pref_button_spacing = 0


define gui.page_spacing = 0


define gui.slot_spacing = 9


define gui.main_menu_text_xalign = 1.0








define gui.frame_borders = Borders(4, 4, 4, 4)


define gui.confirm_frame_borders = Borders(34, 34, 34, 34)


define gui.skip_frame_borders = Borders(14, 5, 42, 5)


define gui.notify_frame_borders = Borders(14, 5, 34, 5)


define gui.frame_tile = False











define gui.bar_size = 21
define gui.scrollbar_size = 10
define gui.slider_size = 21


define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False


define gui.bar_borders = Borders(4, 4, 4, 4)
define gui.scrollbar_borders = Borders(4, 4, 4, 4)
define gui.slider_borders = Borders(4, 4, 4, 4)


define gui.vbar_borders = Borders(4, 4, 4, 4)
define gui.vscrollbar_borders = Borders(4, 4, 4, 4)
define gui.vslider_borders = Borders(4, 4, 4, 4)



define gui.unscrollable = "hide"







define config.history_length = 250



define gui.history_height = 117



define gui.history_name_xpos = 130
define gui.history_name_ypos = 0
define gui.history_name_width = 130
define gui.history_name_xalign = 1.0


define gui.history_text_xpos = 142
define gui.history_text_ypos = 2
define gui.history_text_width = 617
define gui.history_text_xalign = 0.0







define gui.nvl_borders = Borders(0, 9, 0, 17)



define gui.nvl_list_length = 6



define gui.nvl_height = 96



define gui.nvl_spacing = 9



define gui.nvl_name_xpos = 359
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 125
define gui.nvl_name_xalign = 1.0


define gui.nvl_text_xpos = 375
define gui.nvl_text_ypos = 7
define gui.nvl_text_width = 492
define gui.nvl_text_xalign = 0.0



define gui.nvl_thought_xpos = 200
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 650
define gui.nvl_thought_xalign = 0.0


define gui.nvl_button_xpos = 375
define gui.nvl_button_xalign = 0.0







define gui.language = "unicode"






init python:



    if renpy.variant("touch"):
        
        gui.quick_button_borders = Borders(34, 12, 34, 0)



    if renpy.variant("small"):
        
        
        gui.text_size = 25
        gui.name_text_size = 30
        gui.notify_text_size = 21
        gui.interface_text_size = 20
        gui.button_text_size = 25
        gui.label_text_size = 29
        
        
        gui.textbox_height = 150
        gui.name_xpos = 150
        gui.text_xpos = 77
        gui.text_ypos = 520
        gui.text_width = 1000
        gui.choice_button_text_size = gui.text_size
        
        gui.slider_size = 30
        
        gui.choice_button_width = 250
        
        gui.navigation_spacing = 25
        gui.pref_button_spacing = 9
        
        gui.history_height = 159
        gui.history_text_width = 575
        
        gui.quick_button_text_size = 17
        
        
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2
        
        
        gui.nvl_height = 142
        
        gui.nvl_name_width = 255
        gui.nvl_name_xpos = 271
        
        gui.nvl_text_width = 763
        gui.nvl_text_xpos = 288
        gui.nvl_text_ypos = 5
        
        gui.nvl_thought_width = 1033
        gui.nvl_thought_xpos = 17
        
        gui.nvl_button_width = 1033
        gui.nvl_button_xpos = 17
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
