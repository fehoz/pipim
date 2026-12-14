# pipim

This repository holds pipim, a dependency-free Python helper that makes mac oui on network identifiers predictable.

pipim: compact net utility for mac oui (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Why

The tool exists because 4-byte ASNs can be written as plain integers or in asdot notation. A related trap is that leading zeros in dotted IPv4 are octal to some libraries.

## Install

```sh
pip install git+https://github.com/fehoz/pipim
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m pipim input.net
```

Or from code:

```python
from main import run

status = run(["--fix", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N records |
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |

## Edge cases it handles

- Zone identifiers such as %eth0 are part of link-local IPv6 text.
- CIDR blocks with host bits set are accepted by some tools and rejected by others.
- IPv6 addresses have several valid textual forms for the same value.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Limitations

It does not try to repair every malformed record; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

4-byte ASNs can be written as plain integers or in asdot notation. Leading zeros in dotted IPv4 are octal to some libraries. Zone identifiers such as %eth0 are part of link-local IPv6 text. CIDR blocks with host bits set are accepted by some tools and rejected by others. IPv6 addresses have several valid textual forms for the same value. Private and reserved ranges change slowly but do change (RFC 6890 and successors).

## Example report

```
pipim: record 1: fix - 4-byte ASNs can be written as plain integers or in asdot not
pipim: record 2: warn - leading zeros in dotted IPv4 are octal to some libraries
pipim: record 3: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
pipim: record 4: warn - CIDR blocks with host bits set are accepted by some tools an
pipim: record 5: fix - IPv6 addresses have several valid textual forms for the same
pipim: record 6: ok - private and reserved ranges change slowly but do change (RFC
pipim: record 7: warn - 4-byte ASNs can be written as plain integers or in asdot not
pipim: record 8: ok - leading zeros in dotted IPv4 are octal to some libraries
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. There is no configuration file, only flags. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
