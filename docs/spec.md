# Project: Daily log

## Problem
I write missions and a daily reflection, then lose them in prose. I want a fixed
structure I can scan in ten seconds and paste into a task list.

## User
Me, daily. One file per day.

## Input -> Output
Input: a text file with two sections:

    MISSIONS:
    - one mission per line

    REFLECTION:
    free text about what I did, what went wrong, what I learned

Output JSON:

    {
      "tasks": [{"text": "...", "urgency": "urgent|soon|later", "why": "..."}],
      "reflection": {"went_well": ["..."], "went_wrong": ["..."], "learned": "..."},
      "summary": "<= 40 words"
    }

## Success metric
10 hand-labelled logs. Pass = urgency agreement >= 8/10, all tasks found,
no invented tasks.

## Out of scope
- No UI, no database, no reminders.
- Plain text input only.
- One day per file; no history.
