from evaluate import evaluate
from rewrite import rewrite

CASES = [
    "We need to leverage cross-functional synergies to utilize our bandwidth effectively.",
    "I am writing to inform you that the meeting has been postponed until further notice.",
    "Please be advised that your request has been received and will be processed accordingly.",
    "The implementation of this feature will necessitate additional resource allocation.",
    "Kindly revert at your earliest convenience regarding the aforementioned matter.",
]


def check(got, case):
    return len(got.split()) <= 40


evaluate("rewrite", CASES, rewrite, check)
