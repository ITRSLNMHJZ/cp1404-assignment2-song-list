"""SongCollection class for the Song List 2.0 assignment."""

import json

from song import Song


class SongCollection:
    """Manage a collection of Song objects."""

    def __init__(self):
        """Initialise an empty song collection."""
        self.songs = []

    def __str__(self):
        """Return each song on a separate line."""
        return "\n".join(str(song) for song in self.songs)

    def add_song(self, song):
        """Add a Song object to the collection."""
        self.songs.append(song)

    def get_number_of_unlearned_songs(self):
        """Return the number of songs still to learn."""
        return sum(not song.is_learned for song in self.songs)

    def get_number_of_learned_songs(self):
        """Return the number of learned songs."""
        return sum(song.is_learned for song in self.songs)

    def load_songs(self, filename):
        """Load songs from a JSON file and append them to the collection."""
        with open(filename, "r", encoding="utf-8") as in_file:
            song_data = json.load(in_file)
        # 把 JSON 中的每条字典记录转换成 Song 对象，而不是保留原始字典。
        # Convert each JSON record into a Song object instead of keeping raw dictionaries.
        for item in song_data:
            song = Song(
                item["title"],
                item["artist"],
                item["year"],
                item["is_learned"],
            )
            self.songs.append(song)

    def save_songs(self, filename):
        """Save all songs in the collection to a JSON file."""
        # 保存每首歌的四个字段，使 JSON 文件之后能重新加载为 Song 对象。
        # Save all four fields so the JSON file can later be loaded back into Song objects.
        song_data = [
            {
                "title": song.title,
                "artist": song.artist,
                "year": song.year,
                "is_learned": song.is_learned,
            }
            for song in self.songs
        ]
        with open(filename, "w", encoding="utf-8") as out_file:
            json.dump(song_data, out_file, indent=4)

    def sort(self, key):
        """Sort songs by the given key, then by title."""
        # 先按传入字段排序；字段值相同时，再按标题排序。
        # Sort by the requested key, then use the title as the tie-breaker.
        self.songs.sort(key=lambda song: (getattr(song, key), song.title))
