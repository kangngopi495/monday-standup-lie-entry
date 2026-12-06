"""Monday Standup Lie entry: write the one-liner to /output/entry.txt."""
from pathlib import Path

# The lie every developer tells on Monday morning: the PR is "basically
# done", blocked only on a review that only they can give, and they have
# not even opened it since Friday.
LINE = (
    "Yeah, the PR's basically done \u2014 just waiting on one last review, "
    "from me, and I haven't opened it since Friday."
)

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
