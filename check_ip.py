"""Print the IP address that the test service sees."""

from gateway import get


if __name__ == "__main__":
    with get("https://httpbin.org/ip") as response:
        try:
            print("Exit IP:", response.json()["origin"])
        except (ValueError, KeyError, TypeError):
            raise SystemExit("The IP check returned an unexpected response.") from None
