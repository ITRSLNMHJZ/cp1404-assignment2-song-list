"""Song class for the Song List 2.0 assignment."""


class Song:
    """Represent a song and whether the user has learned it."""

    def __init__(self, title="", artist="", year=0, is_learned=False):
        """Initialise a song with the given details."""
        self.title = title
        self.artist = artist
        self.year = year
        self.is_learned = is_learned

    def __str__(self):
        """Return a readable representation of the song."""
        return f"{self.title} by {self.artist} ({self.year})"

    def mark_learned(self):
        """Mark this song as learned."""
        self.is_learned = True

    def mark_unlearned(self):
        """Mark this song as unlearned."""
        self.is_learned = False
