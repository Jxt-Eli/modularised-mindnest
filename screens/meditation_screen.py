from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout

class MeditationScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()

    def build_ui(self):
        root = FloatLayout()
        self.add_widget(root)
