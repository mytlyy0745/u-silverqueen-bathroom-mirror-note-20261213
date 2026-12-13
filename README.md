# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

A judged-artifact entry for the make.fun competition
`u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31`.

The entry is a single warm, witty line a real person would stick on a
bathroom mirror for a partner, kid, or housemate to find in the morning:

> You look great. Yes, even with toothpaste on your chin and bedhead at full volume — wipe, sip coffee, go be somebody's good day. Love you.

## Run

```bash
python3 main.py
```

This writes the line (138 characters, UTF-8, within the 1–140 character
limit) to `/output/entry.txt`, creating `/output` if needed. If `/output`
is not writable, it falls back to `entry.txt` in the current directory.
Standard library only; no dependencies.
