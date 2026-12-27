from pathlib import Path

path = Path("django-src/docs/topics/db/transactions.txt")


def is_underline(line):
    return len(line) >= 3 and set(line) in ({"="}, {"-"})


def split_sections(lines):
    sections = []
    heading = None
    current_text = []

    for line in lines:
        if is_underline(line):
            if not current_text:          # top "====" line: no title before it
                continue
            title = current_text.pop()    # the line before the underline
            if heading is not None:       # save the section that just ended
                sections.append({"heading": heading, "text": "\n".join(current_text)})
            heading = title
            current_text = []
        else:
            current_text.append(line)

    if heading is not None:               # save the last section
        sections.append({"heading": heading, "text": "\n".join(current_text)})

    return sections


test = ["=====", "Title", "=====", "intro text", "Part A", "------", "text of A"]
for s in split_sections(test):
    print(len(s["text"].split()), "words |", s["heading"])

print("-----")

lines = path.read_text(encoding="utf-8").splitlines()
for s in split_sections(lines):
    print(len(s["text"].split()), "words |", s["heading"])