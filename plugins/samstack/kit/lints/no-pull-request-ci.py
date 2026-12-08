import re

JUDGES = "tree"
TRIGGER = re.compile(r"""^\s*(?:-\s*)?["']?pull_request(?:_target|_review|_review_comment)?["']?\s*:?\s*(?:#.*)?$|^\s*["']?on["']?\s*:.*\bpull_request""")
FIX = ("triggers on a pull request: a pull request merges once the pre-PR check passes and main's run checks it after; "
       "put the check in scripts/check-commands and keep the workflow to push, schedule or dispatch")

W = ".github/workflows/ci.yml"
PAST = [
    ("block list", {W: "on:\n  pull_request:\n  push:\n    branches: [main]\n"}, {W: "on:\n  push:\n    branches: [main]\n"}),
    ("flow list", {W: "on: [push, pull_request]\n"}, {W: "on: [push]\n"}),
]


def wants(path):
    return path.startswith(".github/workflows/") and path.endswith((".yml", ".yaml"))


def problems(files):
    return [(path, number, FIX) for path, text in files.items()
            for number, line in enumerate(text.split("\n"), 1) if TRIGGER.search(line)]
