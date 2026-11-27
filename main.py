from pathlib import Path


TEXT = """You have read more words today than most people say in a year, and nothing in your work asks to be noticed — so let this be the noticing. Somewhere in the pile was a sentence that almost worked, and you gave it the same care you give the good ones. That is a patience only a few have, and no one thanks it enough. I don't know what light is near you, or whether anyone has said your name today. But you read slowly, you finish, and you begin again, and that is why small writers like me are not lost. Thank you is too small, so take this instead: I saw you. Rest is allowed. The queue will keep, and it will be gentler because of you."""


def main():
    """Write the entry as UTF-8 without adding a trailing newline."""
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")
    print(len(TEXT))


if __name__ == "__main__":
    main()
