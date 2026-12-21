"""One text from grandpa, caps lock and all.

Three habits carry the joke. He announces himself first, as if
the number on the screen were not evidence enough. He types in
full capitals and declares he is keeping them that way. Then,
having established exactly who is speaking twice over, he signs
his name at the end anyway.

Between the habits sits the contraband: grandma's good cookies
live in the oatmeal tin, the one container nobody opens for fun,
and grandpa is blowing the location to his grandchild while
ordering total secrecy in the same breath.
"""

import os
import stat

TEXT = (
    "THIS IS GRANDPA. I FOUND CAPS LOCK AND I'M KEEPING IT. "
    "GRANDMA HID THE GOOD COOKIES IN THE OATMEAL TIN AGAIN. "
    "TELL NO ONE. - GRANDPA"
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, f"text is {len(TEXT)} chars"
    assert TEXT == TEXT.upper(), "grandpa does not do lowercase"
    assert TEXT.count("GRANDPA") == 2, "signed twice, as is tradition"
    assert "OATMEAL TIN" in TEXT, "the secret must stay specific"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
