# folder-stats

A command-line tool that reads every `.txt` file in a folder and prints a report: lines and words per file, total words, and the most common words. The report is also saved to `report.txt`.

## How to run it

1. Download or clone this repo.
2. Open a terminal in the project folder.
3. Run the script on a folder of text files:

```
python stats.py R_Folder
```

The `R_Folder` folder has sample files you can try. No packages need to be installed, since the script only uses Python's built-in libraries.

## Example output
```
Scanned 3 files
notes1.txt: 2 lines, 7 words
notes2.txt: 3 lines, 11 words
notes3.txt: 1 lines, 7 words
Total: 25 words
Most common words: the (4), dog (3), blah (3)
```
## What it handles

- Missing folder name: prints a usage message
- Folder that doesn't exist: prints an error
- Folder with no `.txt` files: prints a message
- Unreadable files: skips them and keeps going
- Capital letters and punctuation: "The", "the", and "the." count as the same word

## Built with

Python 3 (`pathlib`, `collections`, `sys`)