#!/usr/bin/env python3
"""The 1,000-Sat Receipt — one-line entry for One Line, 2027: The Bold Bitcoin and AI Call.

Writes the final line to /output/entry.txt. The line stakes a bold,
checkable 2027 claim: an AI agent paying another agent 1,000 sats for a
task no human ordered, with Bitcoin's Lightning volume doubling — the
machine economy's first receipt, checkable at the end of 2027.
"""
import os

ENTRY = "Before 2027 ends, an AI agent will pay another agent 1,000 sats for a task no human ordered, and Bitcoin's Lightning volume will double — the machine economy's first receipt."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
