import os

ENTRY = """AI Shorts: HOOK 0-2s 06:00 alarm close-up, "My AI farmed a testnet while I slept", loop "did it pay?". CAPTIONS word-by-word Inter, nums yellow. BEATS 2s re-hook, 6s 02:00, 10s 03:30, 14s 05:00, 18s fail, 24s balance, 28s next Q. TOOLS Veo3, ElevenLabs, CapCut. SERIES same frame."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
