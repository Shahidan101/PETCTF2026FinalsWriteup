#!/usr/bin/env python3

import json, sys, hashlib, base64


def verify(a, b, k):
    if a <= 0 or b <= 0:
        return False
    if a.bit_length() <= 2048 or b.bit_length() <= 2048:
        return False
    num = a**2 + a * b + b**2
    denom = 2 * a * b + 1
    return num % denom == 0 and num // denom == k


def main():
    with open("challenge_data.json") as f:
        data = json.load(f)

    proof = hashlib.sha256()

    for r in data["rounds"]:
        k = int(r["k"])
        print(f"Round {r['round']}: k = {k}, level = {r['level']}")
        try:
            inp = json.loads(input("> "))
            a, b = int(inp["a"]), int(inp["b"])
        except Exception:
            print("Bad input."); return

        if not verify(a, b, k):
            print("Wrong."); return

        a_bytes = a.to_bytes((a.bit_length() + 7) // 8, "big")[-32:]
        b_bytes = b.to_bytes((b.bit_length() + 7) // 8, "big")[-32:]
        proof.update(a_bytes + b_bytes)
        print("OK")

    key = proof.digest()
    enc = base64.b64decode(data["proof"])
    flag = bytes(e ^ k for e, k in zip(enc, (key * 2)[: len(enc)]))
    try:
        print(flag.decode())
    except UnicodeDecodeError:
        print("Proof mismatch.")


if __name__ == "__main__":
    main()
