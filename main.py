"""Write one poem about the last message never sent.

The poem is the apology typed on the night someone died, never sent
because the writer believed there would be a morning to send it in.
It is embedded here as a plain string and written, unchanged, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network.
"""

import os

POEM = """I wrote the apology the night you died.
Not knowing. The phone lit up my face
while somewhere a nurse was closing your eyes.

I'm sorry I never said it right.
I'm sorry I let the silence win.
I typed it all, then set the phone down,
thinking there'd be time to press send in the morning.

Morning came with your name in a stranger's voice.
The condolences poured in, one by one,
and there it sat, underneath them all —
my sorry, still in drafts, still waiting
for a reply that would never come.

Some nights I read it the way you read a letter
addressed to a house that burned down years ago:
every word correct, every word too late.
"""


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(POEM)


if __name__ == "__main__":
    main()
