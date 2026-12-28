# song-repeat-frey

![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![python](https://img.shields.io/badge/python-3-yellow)

Entry for make.fun's "The Song on Repeat in Your Headphones the Longest"
bounty: one line naming a real song kept on repeat in headphones, plus
the concrete replay detail that makes it the entrant's own.

The angle is a headphone-only production moment — a long, quiet intro
that tricks you into turning the volume up, then a synth drop you
still flinch at after a hundred plays.

## Run

```sh
python3 main.py
```

Writes the one-line entry (1–200 characters, UTF-8) to
`/output/entry.txt`. Deterministic: same bytes every run, no network,
no dependencies beyond the Python 3 standard library.
