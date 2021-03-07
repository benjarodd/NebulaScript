"""Small engine to dispatch idea prompts and journal entries."""

from __future__ import annotations

import random
from datetime import datetime
from pathlib import Path
from typing import Iterable, Optional, Sequence, Union


class IdeaDeck:
    def __init__(
        self,
        owner: str = "solo dev",
        journal_path: Union[Path, str] = "journal.md",
        domains: Optional[Sequence[str]] = None,
        disciplines: Optional[Sequence[str]] = None,
    ) -> None:
        self.owner = owner
        self.journal_path = Path(journal_path)
        self.domains = list(domains or [
            "context-aware bots",
            "micro SaaS",
            "composable DeFi tools",
            "edge AI helpers",
            "personal dashboard"
        ])
        self.disciplines = list(disciplines or [
            "storytelling",
            "data observability",
            "automation",
            "observed UX",
            "learning through prototyping"
        ])
        self.techniques = [
            "played as a weekend sketch",
            "sketched for a side-study vlog",
            "serves as a study prompt collector",
            "keeps a hand-drawn backlog",
            "rehearsed within a single commit"
        ]

    def prompt(self, domain: Optional[str] = None) -> str:
        domain = domain or random.choice(self.domains)
        discipline = random.choice(self.disciplines)
        technique = random.choice(self.techniques)
        timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
        return (
            f"[{timestamp}] Idea for {domain} | {discipline} -> {technique}."
        )

    def record_note(self, entry: str, mood: Optional[str] = None) -> None:
        mood = f" ({mood})" if mood else ""
        line = f"{datetime.utcnow().isoformat()} - {self.owner}{mood}: {entry}\n"
        self.journal_path.parent.mkdir(parents=True, exist_ok=True)
        self.journal_path.write_text(self.journal_path.read_text() + line if self.journal_path.exists() else line)

    def add_domain(self, domain: str) -> None:
        if domain not in self.domains:
            self.domains.append(domain)

    def list_choices(self) -> Iterable[str]:
        yield from self.domains
        yield from self.disciplines
        yield from self.techniques
