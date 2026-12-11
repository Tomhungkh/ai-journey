CASES = [
    {
        "name": "hard deadline",
        "missions": [
            "Submit the OS assignment by tomorrow 23:59",
            "Read chapter 4 at some point",
            "Fix the login bug blocking Priya's demo",
        ],
        "expect": ["urgent", "later", "urgent"],
    },
    {
        "name": "no deadlines at all",
        "missions": [
            "Think about the final project topic",
            "Clean up the notes folder",
        ],
        "expect": ["later", "later"],
    },
    {
        "name": "vague with a soft date",
        "missions": [
            "Reply to the professor sometime this week",
            "Reinstall uv",
        ],
        "expect": ["soon", "later"],
    },
    {
        "name": "several urgent items",
        "missions": [
            "Send the report in 2 hours",
            "Pay the hall fee before it expires today",
        ],
        "expect": ["urgent", "urgent"],
    },
    {
        "name": "decoy wording",
        "missions": [
            "URGENT: read this article when you can",
            "Nothing special, but the demo is Friday and it crashes",
        ],
        "expect": ["later", "urgent"],
    },
]
