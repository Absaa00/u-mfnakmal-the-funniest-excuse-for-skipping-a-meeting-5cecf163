# The Funniest Excuse for Skipping a Meeting

[![Built for make.fun](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun)

One razor-sharp line, 200 characters or fewer, that gets you out of a
pointless meeting. Built for the [make.fun](https://make.fun) competition
"The Funniest Excuse for Skipping a Meeting".

## The line

> Sorry, I have to skip — I'm stuck in a meeting about why we have too many meetings, and it's running 40 minutes over.

117 characters. The joke is the trap itself: the only meeting worse than
the one you are skipping is the meeting about meetings.

## How it works

`main.py` is deterministic — no input, no network, no randomness, no clock.
It writes the single line to `/output/entry.txt` (or to the path in
`ENTRY_OUTPUT` when set, which is how local runs are checked).

```sh
python3 main.py
```

Run it twice and the output is byte-identical.

## License

MIT — see [LICENSE](LICENSE).
