"""One reply to end the group chat: price the next screenshot.

Drafts: an emoji vote (starts round two), borrowed mum
authority (not mine to use), and a mock-official ruling
that makes continuing expensive: host Christmas, wash up.
Fifteen words; the gate allows 280 characters.
"""

import os

# Peace through dishes: nobody wants the penalty.
THE_RULING = (
    "Ruling: whoever sends the next screenshot of this "
    "argument hosts Christmas and does the dishes."
)


def court_check(reply):
    if len(reply.split()) > 25:
        raise ValueError("rulings stay short")
    if len(reply) > 280:
        raise ValueError("over the gate")
    if "dishes" not in reply:
        raise ValueError("no penalty, no peace")
    return reply


def post_it(reply):
    for root in ("/output", "./output"):
        try:
            os.makedirs(root, exist_ok=True)
            file_path = os.path.join(root, "entry.txt")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(reply)
            return file_path
        except OSError:
            continue
    raise OSError("the chat is closed")


if __name__ == "__main__":
    verdict = court_check(THE_RULING)
    print(verdict)
    # Revised: log the word count against the 25 cap.
    print(len(verdict.split()), "words, posted to",
          post_it(verdict))
