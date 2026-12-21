"""Grandpa's funniest one-liner, as a text he would really send.

The joke is built from three true grandpa-text habits stacked in
one breath: announcing himself, typing in full caps lock, and
signing his own name at the end of a message that already came
from his number. Between those habits sits the payload, a
conspiracy only a grandchild gets trusted with: grandma hides
the good cookies in the oatmeal tin, the one container nobody
opens on purpose, and grandpa is leaking the location while
demanding total secrecy about it. Every clause earns its place:
the caps are explained, the secret is specific, and the
sign-off lands as the final punchline because he has already
told us twice who is speaking.
"""

import os
import stat

LINE = (
    "THIS IS GRANDPA. I FOUND CAPS LOCK AND I'M KEEPING IT. "
    "GRANDMA HID THE GOOD COOKIES IN THE OATMEAL TIN AGAIN. "
    "TELL NO ONE. - GRANDPA"
)
LIMIT = 200


def main() -> None:
    # One breath, one text: caps lock announced, cookie secret leaked,
    # secrecy demanded, signed by the man who already said who he is.
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars"
    assert LINE == LINE.upper(), "grandpa does not do lowercase"
    assert LINE.count("GRANDPA") == 2, "signed twice, as is tradition"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(
        target,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )


if __name__ == "__main__":
    main()
