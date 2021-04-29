"""Quick script to run a note-taking session with the deck."""

from auroraprompt.core import IdeaDeck


def main() -> None:
    deck = IdeaDeck(owner="benjarodd")
    idea = deck.prompt()
    deck.record_note("Session opened", mood="curious")
    print("Prompt:", idea)
    print("Journal updated with the same timestamp idea.")


if __name__ == "__main__":
    main()
