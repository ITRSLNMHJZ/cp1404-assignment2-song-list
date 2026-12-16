"""
Name: 王镓玮 (3252241059)
Date Started: 2026-12-16
Brief Project Description: Assignment 1's Song List program, updated to use
the Song and SongCollection classes and the JSON data file.
GitHub URL: https://github.com/ITRSLNMHJZ/cp1404-assignment2-song-list.git
"""

from pathlib import Path

from song import Song
from songcollection import SongCollection


BASE_DIR = Path(__file__).resolve().parent
FILENAME = "songs.json"
DATA_PATH = BASE_DIR / FILENAME
MENU_STRING = (
    "Menu:\n"
    "D - Display songs\n"
    "A - Add new song\n"
    "C - Complete a song\n"
    "Q - Quit"
)


def main():
    """Run the song list program until the user quits."""
    print("Song List 1.0 - 王镓玮")
    song_collection = SongCollection()
    # 启动时加载 JSON 并按年份排序，保持 Assignment 1 的显示顺序。
    # Load JSON and sort by year at startup to preserve the Assignment 1 order.
    song_collection.load_songs(DATA_PATH)
    song_collection.sort("year")
    print(f"{len(song_collection.songs)} songs loaded.")
    print(MENU_STRING)
    choice = input(">>> ").upper()
    while choice != "Q":
        if choice == "D":
            display_songs(song_collection)
        elif choice == "A":
            add_song(song_collection)
        elif choice == "C":
            complete_song(song_collection)
        else:
            print("Invalid menu choice")
        print(MENU_STRING)
        choice = input(">>> ").upper()
    song_collection.save_songs(DATA_PATH)
    print(f"{len(song_collection.songs)} songs saved to {FILENAME}")
    print("Make some music!")


def display_songs(song_collection):
    """Display the list of songs sorted by year and then title."""
    if not song_collection.songs:
        print("No songs to display.")
        return
    song_collection.sort("year")
    # 根据最长的标题和歌手名计算列宽，使控制台列表保持对齐。
    # Size the columns from the longest title and artist to keep the console list aligned.
    title_width = max(len(song.title) for song in song_collection.songs) + 2
    artist_width = max(len(song.artist) for song in song_collection.songs) + 2
    for i, song in enumerate(song_collection.songs, start=1):
        marker = " " if song.is_learned else "*"
        print(
            f"{i:2}. {marker} {song.title:<{title_width}}"
            f"- {song.artist:<{artist_width}}({song.year})"
        )
    print(
        f"{song_collection.get_number_of_learned_songs()} songs learned, "
        f"{song_collection.get_number_of_unlearned_songs()} songs still to learn."
    )


def get_valid_string(prompt):
    """Get a non-blank string from the user."""
    value = input(prompt).strip()
    while value == "":
        print("Input can not be blank.")
        value = input(prompt).strip()
    return value


def get_valid_number(prompt, minimum):
    """Get an integer no smaller than minimum, using exception handling."""
    while True:
        try:
            number = int(input(prompt))
            if number < minimum:
                print("Number must be > 0.")
            else:
                return number
        except ValueError:
            print("Invalid input; enter a valid number.")


def add_song(song_collection):
    """Add a new unlearned Song to the collection."""
    print("Enter details for a new song.")
    title = get_valid_string("Title: ")
    artist = get_valid_string("Artist: ")
    year = get_valid_number("Year: ", 1)
    song = Song(title, artist, year)
    song_collection.add_song(song)
    song_collection.sort("year")
    print(f"{song.title} by {song.artist} ({song.year}) added to song list.")


def complete_song(song_collection):
    """Let the user mark one song as learned by entering its number."""
    if song_collection.get_number_of_unlearned_songs() == 0:
        print("No more songs to learn!")
        return
    print("Enter the number of a song to mark as learned.")
    number = get_valid_number(">>> ", 1)
    while number > len(song_collection.songs):
        print("Invalid song number")
        number = get_valid_number(">>> ", 1)
    song = song_collection.songs[number - 1]
    # 控制台程序只把未学会的歌曲标记为已学会，已学会歌曲只显示提示。
    # In the console program only unlearned songs can be marked; learned songs show a message.
    if song.is_learned:
        print(f"You have already learned {song.title}")
    else:
        song.mark_learned()
        print(f"{song.title} by {song.artist} learned")


if __name__ == "__main__":
    main()
