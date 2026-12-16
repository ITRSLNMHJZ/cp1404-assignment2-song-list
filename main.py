"""
Name: 王镓玮 (3252241059)
Date Started: 2026-12-16
Brief Project Description: Song List 2.0, with reusable Song classes and a
Kivy GUI for displaying, sorting, adding, and tracking songs.
GitHub URL: https://github.com/ITRSLNMHJZ/cp1404-assignment2-song-list.git
"""

from pathlib import Path

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.button import Button

from song import Song
from songcollection import SongCollection


# 以当前文件所在目录为基准，确保从任意终端目录启动都能找到项目文件。
# Resolve files from this file's folder so the app works from any working directory.
BASE_DIR = Path(__file__).resolve().parent
SONGS_FILENAME = "songs.json"
KV_FILENAME = "app.kv"
SONGS_PATH = BASE_DIR / SONGS_FILENAME
KV_PATH = BASE_DIR / KV_FILENAME
LEARNED_COLOR = (0.5, 0.5, 0.0, 1.0)
UNLEARNED_COLOR = (0.0, 0.5, 0.5, 1.0)
TEXT_COLOR = (1.0, 1.0, 1.0, 1.0)
ALL_FIELDS_MESSAGE = "All fields must be completed"
INVALID_NUMBER_MESSAGE = "Please enter a valid number"
NON_POSITIVE_YEAR_MESSAGE = "Year must be > 0"


class SongListApp(App):
    """Run the Kivy song-list application."""

    title = "Song List 2.0"

    def build(self):
        """Load the song data and create the graphical interface."""
        # 先加载歌曲数据和 KV 布局，再同步排序结果、歌曲按钮和数量显示。
        # Load data and the KV layout first, then synchronise the UI state.
        self.song_collection = SongCollection()
        self.song_collection.load_songs(SONGS_PATH)
        self.root = Builder.load_file(str(KV_PATH))
        spinner = self.root.ids.sort_spinner
        spinner.bind(text=self.sort_songs)
        self.song_collection.sort(spinner.text.lower())
        self.update_song_buttons()
        self.update_status_labels()
        return self.root

    def update_song_buttons(self):
        """Rebuild the song buttons from the current collection."""
        songs_layout = self.root.ids.songs_layout
        songs_layout.clear_widgets()
        for song in self.song_collection.songs:
            song_button = Button(
                text=self.get_song_button_text(song),
                background_normal="",
                background_down="",
                background_color=self.get_song_button_color(song),
                color=TEXT_COLOR,
                font_size="15sp",
            )
            # 把 Song 对象绑定到按钮上，点击时可以直接更新正确的歌曲。
            # Attach each Song object to its button so a click updates the correct song.
            song_button.song = song
            song_button.bind(on_release=self.toggle_song)
            songs_layout.add_widget(song_button)

    @staticmethod
    def get_song_button_text(song):
        """Return the button label for a song."""
        text = str(song)
        if song.is_learned:
            text += " (learned)"
        return text

    @staticmethod
    def get_song_button_color(song):
        """Return the correct colour for a song button."""
        if song.is_learned:
            return LEARNED_COLOR
        return UNLEARNED_COLOR

    def toggle_song(self, song_button):
        """Toggle a song's learned state and update the interface."""
        # 切换学习状态，并根据新状态显示要求的状态消息。
        # Toggle the learned state and show the required message for the new state.
        song = song_button.song
        if song.is_learned:
            song.mark_unlearned()
            self.root.ids.status_label.text = f"You need to learn {song.title}"
        else:
            song.mark_learned()
            self.root.ids.status_label.text = f"You have learned {song.title}"
        song_button.text = self.get_song_button_text(song)
        song_button.background_color = self.get_song_button_color(song)
        self.update_status_labels()

    def sort_songs(self, spinner, sort_value):
        """Sort the collection and refresh the song buttons."""
        self.song_collection.sort(sort_value.lower())
        self.update_song_buttons()

    def add_song(self):
        """Validate the input fields and add a new unlearned song."""
        title_input = self.root.ids.title_input
        artist_input = self.root.ids.artist_input
        year_input = self.root.ids.year_input
        title = title_input.text.strip()
        artist = artist_input.text.strip()
        year_text = year_input.text.strip()

        # 先检查空字段，再转换年份，保证错误提示的顺序符合作业要求。
        # Check blank fields before parsing the year to keep the error-message order.
        if not title or not artist or not year_text:
            self.root.ids.status_label.text = ALL_FIELDS_MESSAGE
            return

        try:
            year = int(year_text)
        except ValueError:
            self.root.ids.status_label.text = INVALID_NUMBER_MESSAGE
            return

        if year <= 0:
            self.root.ids.status_label.text = NON_POSITIVE_YEAR_MESSAGE
            return

        self.song_collection.add_song(Song(title, artist, year))
        title_input.text = ""
        artist_input.text = ""
        year_input.text = ""
        self.root.ids.status_label.text = ""
        # 按 Spinner 当前选择重新排序，让新歌曲按钮出现在正确位置。
        # Re-sort with the active Spinner key so the new button appears in the right place.
        self.sort_songs(self.root.ids.sort_spinner, self.root.ids.sort_spinner.text)
        self.update_status_labels()

    def clear_fields(self):
        """Clear the new-song text fields and the status message."""
        # Clear 只重置表单和状态消息，不会修改歌曲数据。
        # Clear resets only the form and status message; it does not change song data.
        self.root.ids.title_input.text = ""
        self.root.ids.artist_input.text = ""
        self.root.ids.year_input.text = ""
        self.root.ids.status_label.text = ""

    def update_status_labels(self):
        """Update the learned and unlearned song counts."""
        self.root.ids.to_learn_label.text = (
            f"To learn: {self.song_collection.get_number_of_unlearned_songs()}"
        )
        self.root.ids.learned_label.text = (
            f"Learned: {self.song_collection.get_number_of_learned_songs()}"
        )

    def on_stop(self):
        """Save all changes to the song file when the application closes."""
        # 窗口关闭时，把内存中的歌曲集合写回 songs.json。
        # Save the in-memory collection back to songs.json when the window closes.
        self.song_collection.save_songs(SONGS_PATH)


if __name__ == "__main__":
    SongListApp().run()
