"""Download one authorized video with yt-dlp through the project gateway."""

import argparse

import yt_dlp

from gateway import proxy_url


def download(url):
    options = {
        "proxy": proxy_url(),
        "format": "best",  # One file containing both video and audio.
        "noplaylist": True,
        "playlist_items": "1",
        "socket_timeout": 60,
        "retries": 1,
        "overwrites": False,
        "outtmpl": "downloads/%(id)s.%(ext)s",
    }
    try:
        with yt_dlp.YoutubeDL(options) as client:
            return client.download([url])
    except yt_dlp.utils.DownloadError:
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Video URL you have permission to download")
    raise SystemExit(download(parser.parse_args().url))
