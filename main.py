"""A single poem about the last message never sent.

The poem is the apology typed on the night someone died, kept in
drafts because the writer believed morning would still be there to
send it in. It is assembled from stanzas below and written verbatim
to $MAKEFUN_OUTPUT_DIR/entry.txt. The competition gate requires
1-1000 characters; this poem sits well inside it. Standard library
only, no network.
"""

import os

VERSES = (
    (
        "I wrote the apology the night you died.",
        "Not knowing. The phone lit up my face",
        "while somewhere a nurse was closing your eyes.",
    ),
    (
        "I'm sorry I never said it right.",
        "I'm sorry I let the silence win.",
        "I typed it all, then set the phone down,",
        "thinking there'd be time to press send in the morning.",
    ),
    (
        "Morning came with your name in a stranger's voice.",
        "The condolences poured in, one by one,",
        "and there it sat, underneath them all \u2014",
        "my sorry, still in drafts, still waiting",
        "for a reply that would never come.",
    ),
    (
        "Some nights I read it the way you read a letter",
        "addressed to a house that burned down years ago:",
        "every word correct, every word too late.",
    ),
)


def compose_poem(verses):
    """Join the stanzas with a blank line and end with one newline."""
    blocks = ["\n".join(stanza) for stanza in verses]
    return "\n\n".join(blocks) + "\n"


def write_entry(directory, text):
    """Write the poem to entry.txt inside directory, creating it first."""
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(text)
    return destination


def run():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    poem = compose_poem(VERSES)
    if not 1 <= len(poem) <= 1000:
        raise SystemExit("poem is outside the 1-1000 character gate")
    return write_entry(target, poem)


if __name__ == "__main__":
    run()
