import sys
from pathlib import Path
from collections import Counter
#Error handling
if len(sys.argv) < 2:
    sys.exit("Usage: python stats.py <folder>")
folder = Path(sys.argv[1])
if not folder.is_dir():
    sys.exit(f"Error: '{folder}' is not a folder")
files = list(folder.glob("*.txt"))
if not files:
    sys.exit(f"No .txt files found in '{folder}'")
#Values
report_lines = []
total_files = len(files)
total_words = 0
count = Counter()

report_lines.append(f"Scanned {total_files} files")
for file_folder in folder.glob("*.txt"):
    #Specific values for each file in the folder and error handling
    try:
        textIn_file = file_folder.read_text()
    except (UnicodeDecodeError, OSError):
        print(f"Skipping {file_folder.name}: could not read file")
        continue
    lines_amount = len(textIn_file.splitlines())
    words = textIn_file.split()
    #Count the total words
    total_words += len(words)
    #Print each file
    report_lines.append(f"{file_folder.name}: {lines_amount} lines, {len(words)} words")
    #Count common words
    cleaned_words = []
    for w in words:
        cleaned = w.lower().strip('.,!?"\'')
        if cleaned:
            cleaned_words.append(cleaned)
    count.update(cleaned_words)
#Set up the common words
most_common_words = count.most_common(3)
parts = [f"{word} ({n})" for word, n in most_common_words]
#Print result
report_lines.append(f"Total: {total_words} words")
report_lines.append(f"Most common words: {", ".join(parts)}")
for line in report_lines:
    print(line)

#Saved the result to a report file
Path("report.txt").write_text("\n".join(report_lines))

    
