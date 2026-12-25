# Shorts Hook Lab

Analyze short-form video scripts before you shoot. Scores hooks, re-hooks, answer timing, and CTA placement using the TRAP framework (Tease, Re-hook, Answer late, Push to next).

## Why
Most Shorts die in the first 3 seconds or leak the answer too early. This tool checks your script line by line and tells you exactly where viewers will leave.

## Install
```bash
pip install -e .
```

## Usage
```bash
shorts-hook-lab analyze script.txt
shorts-hook-lab analyze script.txt --json
```

Script format: one beat per line.

## What it checks
- Hook strength in first 2 lines (question, number, contradiction, result-first)
- Re-hook every 4-5 lines
- Answer position (late answer scores higher)
- CTA at the end, not the middle
- Line length for spoken delivery (~35-45s total)

## Example
```
You paid $90. Your balance dropped by $30.
Where did $60 go?
...
Subscribe for the next trap.
```

## License
MIT
