import os
import sys

# Get the absolute path of the project root directory
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
# Add the project root to Python path if it's not already there
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from kivy.config import Config
Config.set('graphics', 'resizable', '1')

from kivy.core.window import Window
from kivymd.app import MDApp
from kivy.core.text import LabelBase
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from screens.home_screen import HomeScreen
from screens.settings_screen import SettingsScreen
from screens.meditation_screen import MeditationScreen
from screens.journal_screen import JournalScreen
from backend.viginere_cipher import process_text, create_tabula_recta
from backend.memory import JournalManager
from backend.settingsmanager import SettingsManager

class MindNestScreenManager(ScreenManager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Add all your screens here
        self.add_widget(HomeScreen(name="home"))
        self.add_widget(SettingsScreen(name="settings"))
        
        # Set the initial screen
        self.current = "home"

class MindNestApp(MDApp):
    def build(self):
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(SettingsScreen(name='settings'))
        sm.add_widget(MeditationScreen(name='meditation'))
        sm.add_widget(JournalScreen(name='journal'))
        return sm

if __name__ == '__main__':
    MindNestApp().run()
