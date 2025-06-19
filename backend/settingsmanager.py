import json
import os

class SettingsManager:
    def __init__(self, settings_file='user_settings.json'):
        self.settings_file = settings_file
        self.default_settings = {
            "theme": "light",              # or "dark" or "auto"
            "font_size": "medium",         # small, medium, large
            "font_style": "modern",        # modern, serif, handwriting
            "line_spacing": 1.5,           # 1.0, 1.5, 2.0
            "journal_password": None,      # password hash or None
            "entry_lock_enabled": False,   # true if individual entries require auth
            "reminder_enabled": False,     # enable journal reminders
            "reminder_time": "21:00",      # 24h format
            "auto_backup": False,          # auto-backup entries to .json
        }

        self.settings = {}
        self.load_settings()

    def load_settings(self):
        """Load settings from file or use defaults."""
        if not os.path.exists(self.settings_file):
            self.settings = self.default_settings.copy()
            self.save_settings()
        else:
            try:
                with open(self.settings_file, 'r') as f:
                    self.settings = json.load(f)

                # Ensure any missing keys get default values
                for key, value in self.default_settings.items():
                    if key not in self.settings:
                        self.settings[key] = value

            except (json.JSONDecodeError, IOError):
                # Corrupted or unreadable settings file
                self.settings = self.default_settings.copy()
                self.save_settings()

    def save_settings(self):
        """Write current settings to file."""
        with open(self.settings_file, 'w') as f:
            json.dump(self.settings, f, indent=4)

    def get(self, key):
        """Get a setting value."""
        return self.settings.get(key, self.default_settings.get(key))

    def set(self, key, value):
        """Set and save a setting value."""
        self.settings[key] = value
        self.save_settings()

    def reset(self):
        """Reset all settings to defaults."""
        self.settings = self.default_settings.copy()
        self.save_settings()
