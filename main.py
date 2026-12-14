"""pipim: compact net utility for mac oui (python)"""
import sys

def run(args: list[str]) -> int:
    print("pipim: mac-oui ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
