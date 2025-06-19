from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle
from core.interactive import add_interactive_behavior
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
import os

class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.full_glass = None
        self.glass_edge = None
        self.outer_glow = None   # This line is what saves your ass

        self.build_ui()

    def go_to_home(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.manager.transition.direction = 'right'
            self.manager.current = 'home'

    def build_ui(self):
        root = FloatLayout()
        img_path = os.path.join('assets', 'background_screens', 'mobile_glassmorphism.png')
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
            Color(1, 1, 1, 0)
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

        # Create a pill-shaped glassmorphic home button
        home_btn = Widget(
            size_hint=(None, None),
            size=(100, 40),
            pos_hint={'x': 0.05, 'top': 0.95}
        )

        with home_btn.canvas.before:
            # Translucent pill background
            Color(1, 1, 1, 0.15)
            self.home_btn_bg = RoundedRectangle(
                pos=home_btn.pos,
                size=home_btn.size,
                radius=[20]
            )
            # Glowing border
            Color(1, 1, 1, 0.8)
            self.home_btn_border = Line(
                rounded_rectangle=(home_btn.x, home_btn.y, home_btn.width, home_btn.height, 20),
                width=1.4
            )

        def update_home_btn(instance, value):
            self.home_btn_bg.pos = instance.pos
            self.home_btn_bg.size = instance.size
            self.home_btn_border.rounded_rectangle = (
                instance.x, instance.y, instance.width, instance.height, 20
            )

        '''home_btn.bind(pos=lambda inst, val: setattr(self.home_btn_border, 'pos', val),
                size=lambda inst, val: setattr(self.home_btn_border, 'size', val))'''
        home_btn.bind(pos=update_home_btn, size=update_home_btn)
        add_interactive_behavior(home_btn)
        home_btn.bind(on_touch_down=self.go_to_home)
        root.add_widget(home_btn)

        self.add_widget(root)
