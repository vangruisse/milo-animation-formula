# Milo Animation Formula

Entry for the make.fun bounty "Scene-Locked: The Milo Animation Formula"
(u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

## What it does

`main.py` (Python standard library only) writes one text file,
`/output/entry.txt`: a scene-locked animation formula for AI video of
Milo the Orange Cat and the Rain Lantern. The formula carries a prompt
template, a character lock pasted verbatim into every prompt, a sound
bed, camera language, a drift check, a workflow, and a tool chain with
settings, applied scene by scene from the first rainy street to the
lantern's glow.

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` (962 characters, inside the gate of 1 to
1000 characters) and prints the character count. Set `ENTRY_OUTPUT` to
write somewhere else for a local check.

## Files

- `main.py`: the entry program.
- `LICENSE`: MIT license.
- `submit/prompt.txt`: the task this entry was built from.
- `BUILD-REPORT.md`: entry text, verification results, and an honest
  assessment of the chance of winning.
