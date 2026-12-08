import os
from pathlib import Path
from tempfile import NamedTemporaryFile


FORMULA = (
    "1) 00:00 UTC: seed 28d Binance SOL/USDT 1m bars, Helius active signers, "
    "Santiment SOL sentiment.\n"
    "2) Poll every 5m; switch to 1m for 1h on |5m return|>2%. Alert on 2 consecutive "
    "polls with same-sign |15m return|>2% and 15m volume>3x same UTC slot median.\n"
    "3) Slack #sol-risk: UTC, return, vol ratio, links. Redis NX 1h per direction. "
    "Retry gaps/429 3x with backoff; stale bars mute signals and page ops.\n"
    "4) 23:55 UTC: GPT-4o mini cites saved metrics, signer/sentiment shifts and alert "
    "outcomes in a desk digest; archive inputs."
)


def main():
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    with NamedTemporaryFile(dir=output_dir, delete=False) as temporary:
        temporary_path = Path(temporary.name)
        try:
            temporary.write(FORMULA.encode("utf-8"))
            temporary.close()
            temporary_path.replace(target)
        finally:
            temporary_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
