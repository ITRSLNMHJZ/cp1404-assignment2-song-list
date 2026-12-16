"""(Incomplete) Tests for Song class."""
from song import Song


def run_tests():
    """Test Song class."""

    # Test empty song (defaults)
    print("Test empty song:")
    default_song = Song()
    print(default_song)
    assert default_song.artist == ""
    assert default_song.title == ""
    assert default_song.year == 0
    assert default_song.is_learned is False

    # Test initial-value song
    initial_song = Song("My Happiness", "Powderfinger", 1996, True)
    print("Test initial-value song:")
    print(initial_song)
    assert initial_song.title == "My Happiness"
    assert initial_song.artist == "Powderfinger"
    assert initial_song.year == 1996
    assert initial_song.is_learned is True
    assert str(initial_song) == "My Happiness by Powderfinger (1996)"

    # Test marking a song as unlearned and learned
    print("Test changing learned status:")
    initial_song.mark_unlearned()
    assert initial_song.is_learned is False
    initial_song.mark_learned()
    assert initial_song.is_learned is True

    print("All Song tests passed.")


run_tests()
