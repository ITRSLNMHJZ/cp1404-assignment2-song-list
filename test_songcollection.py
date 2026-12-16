"""(Incomplete) Tests for SongCollection class."""
import os

from song import Song
from songcollection import SongCollection


def run_tests():
    """Test SongCollection class."""

    # Test empty SongCollection (defaults)
    print("Test empty SongCollection:")
    song_collection = SongCollection()
    print(song_collection)
    assert song_collection.songs == []

    # Test loading songs
    print("Test loading songs:")
    song_collection.load_songs('songs.json')
    print(song_collection)
    assert len(song_collection.songs) > 0

    # Test adding a new Song with values
    print("Test adding new song:")
    song_collection.add_song(Song("My Happiness", "Powderfinger", 1996, True))
    print(song_collection)
    assert song_collection.songs[-1].title == "My Happiness"

    # Test sorting songs
    print("Test sorting - year:")
    song_collection.sort("year")
    print(song_collection)
    years = [song.year for song in song_collection.songs]
    assert years == sorted(years)

    print("Test sorting - title:")
    song_collection.sort("title")
    titles = [song.title for song in song_collection.songs]
    assert titles == sorted(titles)

    print("Test sorting - artist:")
    song_collection.sort("artist")
    artists = [song.artist for song in song_collection.songs]
    assert artists == sorted(artists)

    # Test that equal sort keys are ordered by title
    print("Test sorting - title as tie-breaker:")
    tie_collection = SongCollection()
    tie_collection.add_song(Song("Zebra", "Same Artist", 2000, False))
    tie_collection.add_song(Song("Alpha", "Same Artist", 2000, False))
    tie_collection.sort("year")
    assert [song.title for song in tie_collection.songs] == ["Alpha", "Zebra"]

    # Test learned and unlearned counts
    print("Test learned and unlearned counts:")
    expected_learned = sum(song.is_learned for song in song_collection.songs)
    expected_unlearned = sum(not song.is_learned for song in song_collection.songs)
    assert song_collection.get_number_of_learned_songs() == expected_learned
    assert song_collection.get_number_of_unlearned_songs() == expected_unlearned
    assert (
        song_collection.get_number_of_learned_songs()
        + song_collection.get_number_of_unlearned_songs()
        == len(song_collection.songs)
    )

    # Test saving songs by reloading them into a new collection
    print("Test saving songs:")
    saved_filename = "test_songs.json"
    song_collection.save_songs(saved_filename)
    loaded_collection = SongCollection()
    loaded_collection.load_songs(saved_filename)
    original_details = [
        (song.title, song.artist, song.year, song.is_learned)
        for song in song_collection.songs
    ]
    loaded_details = [
        (song.title, song.artist, song.year, song.is_learned)
        for song in loaded_collection.songs
    ]
    assert loaded_details == original_details
    os.remove(saved_filename)

    print("All SongCollection tests passed.")


run_tests()
