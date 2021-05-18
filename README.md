# AuroraPrompt

AuroraPrompt is a solo-side CLI that keeps a log of micro project ideas, sketches, and status notes across both web2 and web3-inspired experiments. The goal is to stay in the flow of creating and shipping small practice projects without forcing a full-scale release process.

## What it does
- Randomly assembles short prompts (domain, tech, UX twist) to keep the experimentation queue fresh.
- Keeps a lightweight journal of experiments, with time-boxed thoughts and follow-up notes.
- Offers a basic profile-based scene generator so inspirations feel personalized.

## Usage
1. Install dependencies with your preferred Python environment.
2. Run `python -m auroraprompt.cli prompt` to get a new idea.
3. Use `python -m auroraprompt.cli log "Notes"` to append to the journal.

Everything is designed to be lean so it mimics how a hobbyist would capture bursts of inspiration during spare evenings and weekends.

## Documentation

- `docs/usage.md` expands on each CLI command and shows how to rely on the journal/blueprint helpers.
- `examples/journal_sample.md` walks through how the journal file can chronicle a weekend experiment.
- `scripts/session_writer.py` glues prompt + log calls to show how a session looks in code.
- `docs/roadmap.md` lists the next few mini-features worth sketching.
- `notes/session_notes.md` keeps a few raw snippets about evening tinkering and future hooks.
