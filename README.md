# Leaderboard merger for low point scoring system

This leaderboard merger takes two leaderboards from sailing regattas following the low point scoring system, and merges them together using sail number as a way to identify the same person/team across 2 leaderboards.

---

## Low point scoring system

The low point scoring system adds up all the scores of that competitor and places the competitor with lower scores higher up in the leaderboard. Discards may be distributed depending on the number of races completed as per the Notice of Race or Sailing Instructions. The discards per competitor must be the same.

## Steps

1. Create 2 files: `1.txt` and `2.txt`.
2. Copy and paste 2 leaderboards' text into `1.txt` and `2.txt`, 1 leaderboard per file.
3. Ensure the leaderboards uses a tab ("\t") to seperate columns, not spaces or any other dilemeter.
4. Run the program and input the header names of the leaderboards and number of discards when prompted.
5. Pick whether or not to save merged results as a seperate file called `merged.txt`

## Development Setup

### Prerequisites
Make sure you have Python installed on your system.

### Installation
```bash
pip install pygame
```

### Running Locally
```bash
python main.py
```