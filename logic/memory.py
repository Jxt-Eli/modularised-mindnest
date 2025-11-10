import json
import os
from datetime import datetime
from .viginere_cipher import create_tabula_recta, process_text


class JournalManager:
    def __init__(self, json_path):
        """
        Initialize the JournalManager with the path to the JSON file.
        It loads existing journal entries (if any).
        """
        self.json_path = json_path
        self.entries = []  # List of all journal entries
        self.cipher_entries = {}  # Dictionary of encrypted journal entries
        self.current_index = 0  # Which entry the user is currently viewing
        self.load_entries()

    def load_entries(self):
        """
        Load entries from the JSON file into memory.
        If the file is missing or corrupted, it initializes as an empty list.
        """
        if os.path.exists(self.json_path):
            try:
                with open(self.json_path, 'r') as f:
                    self.entries = json.load(f)
            except json.JSONDecodeError:
                self.entries = []
        else:
            self.entries = []

    def save_entries(self):
        """
        Save all current entries to the JSON file.
        """
        with open(self.json_path, 'w') as f:
            json.dump(self.entries, f, indent=4)

    def get_current_entry(self):
        """
        Return the current journal entry.
        """
        if 0 <= self.current_index < len(self.entries):
            return self.entries[self.current_index]
        return None

    def next_entry(self):
        """
        Move to the next journal entry.
        """
        if self.current_index < len(self.entries) - 1:
            self.current_index += 1
        return self.get_current_entry()

    def previous_entry(self):
        """
        Move to the previous journal entry.
        """
        if self.current_index > 0:
            self.current_index -= 1
        return self.get_current_entry()

    def add_entry(self, mood, text, images=None, voice=None):
        """
        Add a new journal entry with mood, text, and optional images and voice notes.

        Note: If you want to place media inline (e.g. in the middle of text),
        use placeholders like [image:path.jpg] or [voice:path.mp3] in the 'text' itself.
        """
        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        time = now.strftime("%H:%M:%S")

        entry = {
            "date": date,
            "time": time,
            "mood": mood,
            "text": text,
            "images": images if images else [],
            "voice": voice if voice else None
        }

        self.entries.append(entry)
        self.save_entries()

    def update_current_entry(self, updated_data):
        """
        Update the currently viewed journal entry with any new values.
        """
        if 0 <= self.current_index < len(self.entries):
            self.entries[self.current_index].update(updated_data)
            self.save_entries()
        else:
            print("No current entry selected.")

    def add_image_to_current_entry(self, image_path):
        """
        Add an image (as a path or base64 string) to the current entry.
        """
        if 0 <= self.current_index < len(self.entries):
            entry = self.entries[self.current_index]
            if "images" not in entry:
                entry["images"] = []
            entry["images"].append(image_path)
            self.save_entries()

    def add_voice_to_current_entry(self, voice_path):
        """
        Add a voice note (as a file path) to the current entry.
        """
        if 0 <= self.current_index < len(self.entries):
            self.entries[self.current_index]["voice"] = voice_path
            self.save_entries()

    def search_entries(self, keyword=None, mood=None, date=None):
        """
        Search through entries using keyword, mood, or date filters.
        """
        results = self.entries
        if keyword:
            results = [entry for entry in results if keyword.lower() in entry["text"].lower()]
        if mood:
            results = [entry for entry in results if entry["mood"] == mood]
        if date:
            results = [entry for entry in results if entry["date"] == date]
        return results

    def add_cipher_entry(self, sensitive_text, keyword):
        """
        Encrypt and save a sensitive journal entry using Vigenère cipher.
        """
        table, lookup_dict, letters = create_tabula_recta()
        encrypted = process_text(sensitive_text, keyword, table, lookup_dict, letters, mode='encrypt')
        entry_id = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        if not hasattr(self, 'cipher_entries'):
            self.cipher_entries = {}

        self.cipher_entries[entry_id] = {
            "cipher_text": encrypted,
            "keyword": keyword
        }

        self.save_cipher_entries()

    def save_cipher_entries(self):
        """
        Save encrypted journal entries to a separate file.
        """
        cipher_path = self.json_path.replace(".json", "_cipher.json")
        with open(cipher_path, 'w') as f:
            json.dump(self.cipher_entries, f, indent=4)

    def update_cipher_entry(self, entry_id, new_cipher_text=None, new_keyword=None):
        """
        Update an existing encrypted entry.
        """
        if entry_id in self.cipher_entries:
            if new_cipher_text:
                self.cipher_entries[entry_id]["cipher_text"] = new_cipher_text
            if new_keyword:
                self.cipher_entries[entry_id]["keyword"] = new_keyword
            self.save_cipher_entries()
        else:
            print(f"Entry ID {entry_id} not found.")
