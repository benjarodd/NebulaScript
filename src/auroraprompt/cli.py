"""Minimal CLI so the idea deck can be driven from a terminal."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from .blueprints import sample_blueprint
from .core import IdeaDeck


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="AuroraPrompt sketch utilities"
    )
    subparsers = parser.add_subparsers(dest="command")

    prompt = subparsers.add_parser("prompt", help="render a single idea prompt")
    prompt.add_argument("--domain", help="prefer a specific domain", default=None)

    log = subparsers.add_parser("log", help="attach a short note to the journal")
    log.add_argument("entry", help="short text describing what changed")
    log.add_argument("--mood", help="optional mood tag", default=None)
    log.add_argument(
        "--journal",
        help="override the default journal path",
        default=Path("journal.md"),
    )

    blueprint = subparsers.add_parser(
        "blueprint", help="inspect one of the stored idea blueprints"
    )
    blueprint.add_argument(
        "--source",
        type=Path,
        default=Path("data/blueprints.json"),
        help="path to the blueprint definitions",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(args=argv)
    deck = IdeaDeck(owner="benjarodd")

    if args.command == "prompt":
        print(deck.prompt(domain=args.domain))
        return

    if args.command == "log":
        journal_path = Path(args.journal)
        deck = IdeaDeck(owner="benjarodd", journal_path=journal_path)
        deck.record_note(args.entry, mood=args.mood)
        print(f"Appended note to {journal_path}")
        return

    if args.command == "blueprint":
        print(sample_blueprint(args.source))
        return

    parser.print_help()


if __name__ == "__main__":
    main()
