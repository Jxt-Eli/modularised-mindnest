import os

# Get the absolute path to the directory containing this file (its like the gps of home_screen.py, it pinpoints the location of this file   )
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build the path to the custom font file (relative to BASE_DIR)
FONT_PATH = os.path.join(BASE_DIR, '..', 'assets', 'fonts', 'my_font.ttf')

# Convert FONT_PATH to an absolute path (for safety)
FONT_PATH = os.path.abspath(FONT_PATH)

from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle, Line, Ellipse
from kivy.utils import platform
import os
from kivy.core.text import LabelBase
from core.interactive import add_interactive_behavior
from utils.check_gif import check_gif


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()

    def go_to_settings(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.manager.transition.direction = 'left'
            self.manager.current = 'settings'

    def build_ui(self):
        root = FloatLayout()
        
        # Debug prints for image paths
        img_path = os.path.join('assets', 'background_screens', 'final_gradient.png')
        print(f"Looking for background image at: {os.path.abspath(img_path)}")
        print(f"Background image exists: {os.path.exists(img_path)}")
        
        background = Image(source=img_path,
                      allow_stretch=True,
                         keep_ratio=False,
                         size_hint=(1, 1),
                         pos_hint={'x': 0, 'y': 0})
        root.add_widget(background)
        
        # Bold statement
        label = Label(
            text="Hello, Eli!",
            font_name="CustomFont",
            font_size='80sp',
            bold=True,
            color=(0, 0, 0.5, 1),
            size_hint=(None, None),
            size=(400, 100),
            pos_hint={'center_x': 0.5, 'top': 0.6}
        )
        root.add_widget(label)

        # Create a glass effect using RoundedRectangle
        glass = FloatLayout(size_hint=(0.8, None), height=90, pos_hint={'x':0.1, 'y': 0.02})
        with glass.canvas:
            self.glass_color = Color(1, 1, 1, 0.4)
            self.glass_rect = RoundedRectangle(pos=glass.pos, size=glass.size, radius=[30])
        with glass.canvas:
            self.glass_border = Color(1, 1, 1, 0.5)
            self.glass_line = Line(rounded_rectangle=(glass.x, glass.y, glass.width, glass.height, 30), width=1.5)
            
        def update_glass_border(instance, value):
            self.glass_line.rounded_rectangle = (instance.x, instance.y, instance.width, instance.height, 30)
            
        glass.bind(pos=update_glass_border, size=update_glass_border)
        
        def update_glass_rect(instance, value):
            self.glass_rect.pos = instance.pos
            self.glass_rect.size = instance.size

        glass.bind(pos=update_glass_rect, size=update_glass_rect)
        root.add_widget(glass)
        
        # Create a widget for the settings button
        settings_btn = FloatLayout(
            size_hint=(None, None),
            size=(50, 50),
            pos_hint={'x': 0.05, 'top': 0.95}
        )
        
        with settings_btn.canvas.before:
            Color(1, 1, 1, 0.2)
            settings_button = Ellipse(
                pos=settings_btn.pos,
                size=settings_btn.size
            )
            
        def update_settings_pos(instance, value):
            settings_button.pos = instance.pos
            settings_button.size = instance.size
            
        settings_btn.bind(pos=update_settings_pos, size=update_settings_pos)
        root.add_widget(settings_btn)
        
        def create_icon_pos_updater(icon):
            def update_icon_pos(instance, value):
                icon.center_x = instance.center_x
                icon.center_y = instance.center_y
            return update_icon_pos

        # Debug print for settings icon
        settings_icon_path = os.path.join('assets', 'settings.gif')
        print(f"Looking for settings icon at: {os.path.abspath(settings_icon_path)}")
        print(f"Settings icon exists: {os.path.exists(settings_icon_path)}")

        settings_icon = Image(
                source=settings_icon_path,
                anim_delay=0.04,
                size_hint=(None, None),
                size=(40, 40),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        settings_btn.add_widget(settings_icon)
        settings_btn.bind(on_touch_down=self.go_to_settings)

        # Debug prints for other icons
        journal_icon_path = os.path.join('assets', 'background_screens', 'journal.gif')
        chat_icon_path = os.path.join('assets', 'background_screens', 'chat.gif')
        hesitate_icon_path = os.path.join('assets', 'background_screens', 'hesitate.gif')
        
        print(f"Journal icon exists: {os.path.exists(journal_icon_path)}")
        print(f"Chat icon exists: {os.path.exists(chat_icon_path)}")
        print(f"Hesitate icon exists: {os.path.exists(hesitate_icon_path)}")

        # buttons
        btn1 = Widget(size_hint=(None, None), size=(70, 70), pos_hint={'x': 0.1375, 'y': 0.1})
        with btn1.canvas.before:
            Color(1, 1, 1, 0.6)
            rect1 = RoundedRectangle(pos=btn1.pos, size=btn1.size, radius=[20])

        btn1.bind(pos=lambda inst, val: setattr(rect1, 'pos', val),
                 size=lambda inst, val: setattr(rect1, 'size', val))
        
        icon1 = Image(
                source=journal_icon_path,
                anim_delay=0.02,
                size_hint=(None, None),
                size=(50, 50),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        btn1.add_widget(icon1)
        btn1.bind(pos=create_icon_pos_updater(icon1), size=create_icon_pos_updater(icon1))
        create_icon_pos_updater(icon1)(btn1, None)

        btn2 = Widget(size_hint=(None, None), size=(70, 70), pos_hint={'x': 0.425, 'y': 0.1})
        with btn2.canvas.before:
            Color(1, 1, 1, 0.6)
            rect2 = RoundedRectangle(pos=btn2.pos, size=btn2.size, radius=[20])

        btn2.bind(pos=lambda inst, val: setattr(rect2, 'pos', val),
                 size=lambda inst, val: setattr(rect2, 'size', val))
        
        icon2 = Image(
            source=chat_icon_path,
            anim_delay=0.04,
            size_hint=(None, None),
            size=(50, 50),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        btn2.add_widget(icon2)
        btn2.bind(pos=create_icon_pos_updater(icon2), size=create_icon_pos_updater(icon2))
        create_icon_pos_updater(icon2)(btn2, None)

        btn3 = Widget(size_hint=(None, None), size=(70, 70), pos_hint={'x': 0.7125, 'y': 0.1})
        with btn3.canvas.before:
            Color(1, 1, 1, 0.6)
            rect3 = RoundedRectangle(pos=btn3.pos, size=btn3.size, radius=[20])

        btn3.bind(pos=lambda inst, val: setattr(rect3, 'pos', val),
                 size=lambda inst, val: setattr(rect3, 'size', val))
        
        icon3 = Image(
            source=hesitate_icon_path,
            anim_delay=0.03,
            size_hint=(None, None),
            size=(50, 50),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        btn3.add_widget(icon3)
        btn3.bind(pos=create_icon_pos_updater(icon3), size=create_icon_pos_updater(icon3))
        create_icon_pos_updater(icon3)(btn3, None)

        add_interactive_behavior(btn1)
        add_interactive_behavior(btn2)
        add_interactive_behavior(btn3)
        
        glass.add_widget(btn1)
        glass.add_widget(btn2)
        glass.add_widget(btn3)

        self.add_widget(root)

