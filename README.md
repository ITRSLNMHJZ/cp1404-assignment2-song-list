# XUT CP1404 Assignment 2 - Song List 2.0

Assignment 2 for Python Programming, XUT - IT@JCU

By: 王镓玮 (3252241059)

## About the project

Song List 2.0 keeps track of songs the user wants to learn and songs that
have already been learned. The reusable Song and SongCollection classes
are used by both the updated console program and the Kivy GUI.

## Features

1. `Song` stores a title, artist, year, and learned status.
2. `SongCollection` adds songs, counts learned and unlearned songs, loads
   and saves JSON, and sorts by a chosen key and then title.
3. The console program loads `songs.json`, displays songs, adds songs, marks
   unlearned songs as learned, and saves to JSON when the user quits.
4. The GUI loads `songs.json` at startup and saves it when the window closes.
5. The GUI can sort by artist, title, or year; toggle a song between learned
   and unlearned; add a validated song; and clear the input fields.

## Files

- `song.py` - Song class
- `songcollection.py` - SongCollection class
- `a1_classes.py` - updated Assignment 1 console program
- `main.py` - Kivy application
- `app.kv` - Kivy layout
- `test_song.py` - tests for Song
- `test_songcollection.py` - tests for SongCollection
- `songs.json` - current song data
- `songs_backup.json` - copy of the original song data

## How to run

Run the commands from the project folder.

```text
python a1_classes.py
python test_song.py
python test_songcollection.py
python main.py
```

The GUI requires Kivy to be available in the selected Python environment.

The GUI and console program find their JSON data and `app.kv` relative to
the source file, so they can also be launched by absolute path from another
working directory.

Before submitting, verify that the GitHub URL in the module docstrings matches
the repository and that the personal details are correct.
