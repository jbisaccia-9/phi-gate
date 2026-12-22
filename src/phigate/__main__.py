"""CLI:  python -m phigate scan  (eval report) | gate | redact "some text" """
import json
import sys
from collections import Counter
from . import eval as ev, gate
from .patterns import redact


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    if cmd == "suite":
        from .btsuite import run_local
        sys.exit(run_local())
    if cmd == "scan":
        print(json.dumps(ev.evaluate(), indent=2))
    elif cmd == "gate":
        sys.exit(gate.check(ev.evaluate()))
    elif cmd == "redact":
        text, findings = redact(" ".join(sys.argv[2:]))
        print(text)
        # Counts only: stderr often ends up in logs, so never print the values.
        for kind, n in sorted(Counter(kind for kind, _ in findings).items()):
            print(f"  redacted {kind}: {n}", file=sys.stderr)
    else:
        sys.exit(f"unknown command {cmd!r}")


if __name__ == "__main__":
    main()
