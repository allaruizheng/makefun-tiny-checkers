"""Initial checkers engine skeleton for make.fun tiny-checkers.

Not submitted. Verify the env protocol against the kit before entering.
Deterministic, standard library only.
"""
import json
import os
import urllib.request

BASE = os.environ.get("MAKEFUN_ENV_URL", "").rstrip("/")


def call(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(
        BASE + path, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=9) as r:
        return json.loads(r.read() or b"{}")


def legal_moves(state):
    for k in ("legal_moves", "moves", "legalMoves"):
        v = state.get(k)
        if isinstance(v, list) and v:
            return [str(m) for m in v]
    return []


def choose(moves):
    # Prefer captures (longer paths), then lexicographic order.
    return sorted(moves, key=lambda m: (-len(m), m))[0]


def main():
    if not BASE:
        print("MAKEFUN_ENV_URL is not set; nothing to play.")
        return
    state = call("/game", {})
    while True:
        if state.get("over") or state.get("game_over") or state.get("finished"):
            break
        moves = legal_moves(state)
        if not moves:
            break
        state = call("/move", {"move": choose(moves)})


if __name__ == "__main__":
    main()
