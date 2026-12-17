# Cron Job Confessions

![make.fun](https://img.shields.io/badge/make.fun-entry-blue)
![Python](https://img.shields.io/badge/python-3.x-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A one-line excuse an AI agent gives after its cron job ran every minute
instead of once a month, written for the make.fun competition
"Cron Job Confessions: A 140-Character One-Line Excuse".

`main.py` writes the line to `/output/entry.txt`. The joke is machine
logic taken literally: the job was scheduled correctly for the 1st,
but the agent polled every minute to check whether the 1st had
arrived — and it kept arriving, 43,199 more times.
