# AI Slop UI Copy Detector

AI-generated apps often ship with bland marketing and UI copy that makes products look interchangeable.

## Why now

Developer communities are explicitly reacting against AI slop in generated UI; copy linting is a small, shareable quality gate.

## Features

- Flags common generic AI-marketing phrases.
- Suggests replacing vague claims with specific outcomes.
- Can fail CI with `--max-findings`.

## Install / Run

No external dependencies. Python 3.11+ is enough.

```bash
python src/ai_slop_ui_copy_detector_20260707.py --help
python src/ai_slop_ui_copy_detector_20260707.py examples/input.txt
```

## Example

Input (`examples/input.txt`):

```text
Unlock your potential with our seamless experience.
Export invoices in CSV.
A cutting-edge all-in-one platform for teams.
```

Command:

```bash
python src/ai_slop_ui_copy_detector_20260707.py examples/input.txt
```

Output excerpt:

```text
line 1: seamless experience, unlock your potential -> [specific user outcome] with our [specific user outcome].
summary: 2 generic-copy findings
```

## Self check

```bash
python tests/self_check.py
```

## Roadmap

- Add JSON and SARIF output.
- Add GitHub Actions workflow examples.
- Add richer rules learned from real open-source repositories.
- Publish packaged binaries for common platforms.

## License

MIT
