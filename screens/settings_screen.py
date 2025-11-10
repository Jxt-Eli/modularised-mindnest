import assets.fonts
from kivymd.uix.screen import MDScreen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle, RoundedRectangle
from core.interactive import add_mdlabel
from kivy.core.window import Window
import os
from kivy.uix.behaviors import ButtonBehavior
from kivy.core.text import LabelBase
# Register a custom font for use in the app

LabelBase.register(name="CustomFont", fn_regular="assets/fonts/bumbbled.otf")



class SettingsScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.full_glass = None
        self.glass_edge = None
        self.outer_glow = None   # This line is what saves your ass

        self.build_ui()

    def go_to_home(self, instance):
        self.manager.transition.direction = 'right'
        self.manager.current = 'home'

    def build_ui(self):
        root = FloatLayout()
        img_path = os.path.join('assets', 'background_screens', 'final_gradient.png')
        background = Image(source=img_path,
                           allow_stretch=True,
                           keep_ratio=False,
                           size_hint=(1, 1),
                           pos_hint={'x': 0, 'y': 0})
        root.add_widget(background)

        # Full-screen frosted glass layer
        glass_panel = Widget(size_hint=(1, 1), pos_hint={'x': 0, 'y': 0})

        with glass_panel.canvas:
            # Frosted translucent fill
            Color(0.95, 0.95, 0.95, 0.65)
            # syncing position and sizes if the outer lines with the position of the glass panel
            self.full_glass = Rectangle(
                pos=glass_panel.pos,
                size=glass_panel.size
            )

            # GLOW LAYERS: stacked glow lines for soft border effect

            # Inner bright edge
            # Inner border
            Color(0.95, 0.95, 0.95, 0.8)
            self.glow_inner = Line(rectangle=(glass_panel.x, glass_panel.y, glass_panel.width, glass_panel.height), width=2)

            # Middle glow
            Color(0.95, 0.95, 0.95, 0.6)
            self.glow_middle = Line(rectangle=(glass_panel.x, glass_panel.y, glass_panel.width, glass_panel.height), width=4)

            # Outer faint glow
            Color(0.95, 0.95, 0.95, 0.4)
            self.glow_outer = Line(rectangle=(glass_panel.x, glass_panel.y, glass_panel.width, glass_panel.height), width=6)

            def update_glow_lines(instance, value):
                x, y = instance.pos
                w, h = instance.size

                self.glow_inner.rectangle = (x, y, w, h)
                self.glow_middle.rectangle = (x, y, w, h)
                self.glow_outer.rectangle = (x, y, w, h)

            glass_panel.bind(pos=update_glow_lines, size=update_glow_lines)

        # set the layer so that it adjusts to screen resizes and various screen sizes
        def update_glass(instance, value):
            if self.full_glass:
                self.full_glass.pos = instance.pos
                self.full_glass.size = instance.size
            if self.glass_edge:
                self.glass_edge.pos = (instance.x + 4, instance.y + 4)
                self.glass_edge.size = (instance.width - 8, instance.height - 8)
            if self.outer_glow:
                self.outer_glow.rectangle = (0, 0, Window.width, Window.height)


        glass_panel.bind(pos=update_glass, size=update_glass)
        root.add_widget(glass_panel)

        
            
        class ImageButton(ButtonBehavior, Image):
            pass

        home_icon_path = os.path.join('assets', 'background_screens', 'home.png')
        home_btn = ImageButton(
            source=home_icon_path,
            size_hint=(None, None),
            size=(30, 30),
            pos_hint={'x': 0.05, 'top': 0.95}
        )

        # Add press/release effect only to this button
        def on_press_effect(instance):
            instance.opacity = 0.5

        def on_release_effect(instance):
            instance.opacity = 1.0
            self.go_to_home(instance)

        home_btn.bind(on_press=on_press_effect, on_release=on_release_effect)

        root.add_widget(home_btn)

        # I added them here insted of after the glass section function since addind them after the glass_section will mean doing it outside of the build_ui
        # three settings sections and their icons
        # Create a first section with the light and dark mode toggle switch 
        section1 = self.glass_section(pos_hint={'x': 0.1, 'y': 0.7})
        root.add_widget(section1)

        # Add label for section 1 (light/dark mode)
        add_mdlabel(section1, text="Theme Settings", pos_hint={'center_x': 0.45, 'center_y': 0.5}, font_size="30sp", font_name="CustomFont", text_color=(0, 0, 0, 1))

        '''
        light_and_dark_mode_icon = Image(
            source=reminder_icon_path,
            size_hint=(None, None),
            size=(40, 40),
            pos_hint={'x': 0.02, 'center_y': 0.5}  # Center the image in the layout
        )
        section2.add_widget(light_and_dark_mode_icon)
        '''

        # Create a second section with a reminder icon
        section2 = self.glass_section(pos_hint={'x': 0.1, 'y': 0.55})
        root.add_widget(section2)
        
        # Reminder icon path
        reminder_icon_path = os.path.join('assets', 'background_screens', 'bell.png')  # icon path for the reminder icon
        print(f"Looking for reminder icon at: {os.path.abspath(reminder_icon_path)}")
        print(f"Reminder icon exists: {os.path.exists(reminder_icon_path)}")

    
        reminder_icon = Image(
            source=reminder_icon_path,
            size_hint=(None, None),
            size=(40, 40),
            pos_hint={'x': 0.02, 'center_y': 0.5}  # Center the image in the layout
        )
        section2.add_widget(reminder_icon)

        add_mdlabel(section2, text="add journalling reminder", pos_hint={'center_x': 0.45, 'center_y': 0.5}, font_size="30sp", font_name="CustomFont", text_color=(0, 0, 0, 1))

        section3 = self.glass_section(pos_hint={'x': 0.1, 'y': 0.4}) 
        root.add_widget(section3)

        # Reset icon path
        reset_icon_path = os.path.join('assets', 'background_screens', 'reset.png')
        reset_icon = Image(
            source=reset_icon_path,
            size_hint=(None, None),
            size=(40, 40),
            pos_hint={'x': 0.02, 'center_y': 0.5}  # position the icon in the section3
        )
        section3.add_widget(reset_icon)

        # Add label for section 3 (reset)
        add_mdlabel(section3, text="Reset Data", pos_hint={'center_x': 0.45, 'center_y': 0.5}, font_size="30sp", font_name="CustomFont", text_color=(0, 0, 0, 1))

        section4 = self.glass_section(pos_hint={'x': 0.1, 'y': 0.25})
        root.add_widget(section4)

        # Font icon path
        font_icon_path = os.path.join('assets', 'background_screens', 'font.png')  # icon path for the font icon
        font_icon = Image(
            source=font_icon_path,
            size_hint=(None, None),
            size=(40, 40),
            pos_hint={'x': 0.02, 'center_y': 0.5}  # Center the image in the layout
        )
        section4.add_widget(font_icon)

        # Add label for section 4 (font settings)
        add_mdlabel(section4, text="Font Settings", pos_hint={'center_x': 0.45, 'center_y': 0.5}, font_size="0sp", font_name="CustomFont", text_color=(0, 0, 0, 1))
       
        self.add_widget(root)

# this is where the build_ui ends and below are functions and maybe classes that might be created later

    def glass_section(self, pos_hint, height=80, **kwargs):
        glass = FloatLayout(size_hint=(0.8, None), height=80, pos_hint=pos_hint, **kwargs)
        with glass.canvas:
            glass_color = Color(0.95, 0.95, 0.95, 0.8)  # Consistent opacity
            glass_rect = RoundedRectangle(pos=glass.pos, size=glass.size, radius=[40])  # Consistent radius
        with glass.canvas:
            glass_border = Color(1, 0.15, 0.5, 0.6)
            glass_line = Line(rounded_rectangle=(glass.x, glass.y, glass.width, glass.height, 40), width=1.3)
            
        def update_glass_border(instance, value):
            glass_line.rounded_rectangle = (instance.x, instance.y, instance.width, instance.height, 40)
            
        glass.bind(pos=update_glass_border, size=update_glass_border)
        
        def update_glass_rect(instance, value):
            glass_rect.pos = instance.pos
            glass_rect.size = instance.size

        glass.bind(pos=update_glass_rect, size=update_glass_rect)
        return glass

    