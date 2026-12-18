"""Time a single file transfer without keeping the file in memory or on disk."""

import argparse
from time import perf_counter

import requests

from gateway import get


def measure(url, expected_bytes=None):
    start = perf_counter()
    with get(url, stream=True, headers={"Accept-Encoding": "identity"}) as response:
        if response.headers.get("Content-Encoding", "identity").lower() != "identity":
            raise SystemExit("Use a source that serves the original file without compression.")
        if "text/html" in response.headers.get("Content-Type", "").lower():
            raise SystemExit("Received HTML. Use a direct file URL.")
        size = response.headers.get("Content-Length")
        if size and size.isdecimal():
            if expected_bytes is not None and int(size) != expected_bytes:
                raise SystemExit(f"Expected {expected_bytes:,} bytes, server reports {int(size):,}.")
            expected_bytes = int(size)
        if expected_bytes is None or expected_bytes <= 0:
            raise SystemExit("Provide the original file size with --bytes.")
        received = 0
        try:
            for chunk in response.iter_content(1024 * 1024):
                received += len(chunk)
                if received > expected_bytes:
                    raise SystemExit("File exceeds the expected size. Transfer stopped.")
        except requests.RequestException:
            raise SystemExit("Transfer interrupted. No speed recorded.") from None

    elapsed = perf_counter() - start
    if received != expected_bytes:
        raise SystemExit(f"Expected {expected_bytes:,} bytes, received {received:,}.")
    mbps = received * 8 / elapsed / 1_000_000
    print(f"{received:,} bytes in {elapsed:.3f} s | {mbps:.2f} Mbps")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Direct URL of a file you have permission to download")
    parser.add_argument("--bytes", type=int, help="Known file size, defaults to Content-Length")
    args = parser.parse_args()
    measure(args.url, args.bytes)
