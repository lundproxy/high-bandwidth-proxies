# High-Bandwidth Proxies for Video Downloads

<a href="https://www.lundproxy.com/contact.html?subject=High-Bandwidth%20capacity%20plan&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=high-bandwidth-proxies&amp;utm_content=banner"><img src="assets/video-banner.png" width="100%" alt="LundProxy offers 10 Gbps+ project capacity for qualified workloads. Contact sales."></a>

<a href="#how-to-use-lundproxy-with-python-and-yt-dlp"><img src="assets/get-started.png" width="131" alt="Get started"></a>
<a href="https://www.lundproxy.com/developers/products/high-bandwidth-proxy/"><img src="assets/documentation.png" width="160" alt="Documentation"></a>
<a href="https://www.lundproxy.com/app/"><img src="assets/dashboard.png" width="128" alt="Dashboard"></a>
<a href="https://www.lundproxy.com/high-bandwidth-proxy.html#plans"><img src="assets/calculator.png" width="185" alt="Capacity calculator"></a>
<a href="https://t.me/lundproxy"><img src="assets/telegram.png" width="117" alt="Telegram"></a>

[LundProxy High-Bandwidth Proxies](https://www.lundproxy.com/high-bandwidth-proxy.html) route bulk video and audio downloads through a proxy pool configured for your sources and regions. Teams collecting **AI training data**, building media archives, or downloading large files can use their existing tools, including **yt-dlp** and **Python Requests**.

LundProxy offers **10 Gbps or more of shared capacity for qualified projects**. Traffic is unmetered within the agreed plan. Your team chooses which files to download and where to store them.

[How it works](#what-are-high-bandwidth-proxies) · [Use cases](#video-and-audio-use-cases) · [Compare proxies](#which-proxy-should-you-use-for-video-scraping) · [Calculate bandwidth](#how-much-bandwidth-do-you-need-to-download-30-tb-in-8-hours) · [Python and yt-dlp](#how-to-use-lundproxy-with-python-and-yt-dlp) · [FAQ](#frequently-asked-questions) · [Contact](#request-a-project-test)

## What are high-bandwidth proxies?

High-bandwidth proxies are servers that relay large files from a source to your download workers over many simultaneous connections. They’re designed to sustain high transfer rates for long periods. For a video collection project, a useful measure of speed is **how many complete, usable files reach storage per hour**.

Consider a catalog of 120,000 videos. When you index the titles, you can measure progress in pages per second. When you download the recordings at 250 MB each, you need to move **30 TB**. A fast response to the first request tells you little about how long that transfer will take.

### Why use LundProxy for bulk downloads?

- **Capacity planning.** LundProxy engineers use your file sizes, source regions, and delivery window to size a shared pool for your workers.
- **Source-specific routing.** The team tests representative URLs and can route traffic from different sources through separate pools.
- **Predictable transfer costs.** LundProxy quotes a price for the agreed capacity and workload. You pay for that capacity without a separate charge for each GB.
- **Standard proxy support.** Connect over HTTP, HTTPS, or SOCKS5 with project credentials or an IP allowlist. Your team keeps control of retries, file validation, and storage.

[See the technical specifications](https://www.lundproxy.com/high-bandwidth-proxy.html#specs) or [compare LundProxy plans](https://www.lundproxy.com/pricing.html).

## Video and audio use cases

| Workload | What to collect | How to measure success |
| --- | --- | --- |
| [Video datasets for AI training](https://www.lundproxy.com/ai-video-proxy.html) | Licensed clips, captions, and source IDs | Hours of decodable video with matching captions |
| Speech recognition | Audio tracks, timestamps, and transcripts | Hours of speech aligned to transcript segments |
| Media archiving | Full recordings and source checksums | Files that pass a checksum or duration check |
| Video content analysis | Complete clips at a chosen resolution | Clips that pass resolution and frame checks |
| [Multimodal datasets](https://www.lundproxy.com/ai-data.html) | Video, images, and descriptive text | Records with every required asset linked to the same ID |

Only download material you have permission to collect and use. Respect source terms and rate limits.

## Which proxy should you use for video scraping?

Choose a rotating proxy when you need to change the exit IP between requests. Choose a high-bandwidth proxy when the main constraint is how many gigabytes you can reliably download per hour. A video scraping pipeline can use both, first to discover URLs and then to retrieve the media.

| If you need to… | Consider | How to choose |
| --- | --- | --- |
| Download full videos or audio files within a fixed window | [High-Bandwidth Proxies](https://www.lundproxy.com/high-bandwidth-proxy.html) | Size a custom pool by the volume you need to finish per hour. |
| Crawl pages and discover media URLs | [Rotating Proxies](https://www.lundproxy.com/scraping-rotating-proxy.html) | Choose IP rotation or sticky sessions for page requests. |
| Run continuous downloads through residential IPs | [Unlimited Residential](https://www.lundproxy.com/unlimited-residential-bandwidth.html) | Choose a shared download speed from 50 Mbps to 1 Gbps on a dedicated port. |
| Collect video metadata, comments, or captions without downloading recordings | [Video Data API](https://www.lundproxy.com/ai-youtube-api.html) | Request structured data by public video ID or URL. |

## How much bandwidth do you need to download 30 TB in 8 hours?

You need **8.33 Gbps of sustained useful throughput** to store 30 TB in eight hours. Budget additional capacity for connection setup, retries, and time spent waiting on sources.

```text
Required Gbps = dataset size in decimal TB × 8,000 ÷ (hours × 3,600)
```

| Example batch | Total size | Deadline | Minimum average speed |
| --- | ---: | ---: | ---: |
| 24,000 audio files × 100 MB | 2.4 TB | 8 hours | 0.67 Gbps |
| 120,000 video clips × 250 MB | 30 TB | 8 hours | 8.33 Gbps |
| 40,000 recordings × 2.5 GB | 100 TB | 24 hours | 9.26 Gbps |

**Try a 15-minute pilot.** For the 30 TB job, the target is 937.5 GB of validated files every 15 minutes, or 3,750 clips at the assumed average size. If your workers finish 3,000 comparable clips in that time, the batch would take about 10 hours at that pace. Check source response times, retries, and disk write speed before adding workers.

These are planning examples. Use the [proxy bandwidth calculator](https://www.lundproxy.com/high-bandwidth-proxy.html#plans) to estimate the rate for your own dataset.

## How to use LundProxy with Python and yt-dlp

Get the gateway, port, and authentication details assigned to your project. Download [this repository](https://github.com/lundproxy/high-bandwidth-proxies/archive/refs/heads/main.zip), open the extracted directory, and install the dependencies. The examples were tested with Python 3.12.

```sh
python -m pip install -r requirements.txt
```

Create `local_proxy.py` next to [check_ip.py](check_ip.py) and replace the placeholder with your project proxy URL.

```python
PROXY_URL = "http://your-username:your-password@your-gateway.example:PORT"
```

Use the exact username supplied for your project. Percent-encode special characters in each credential, such as `%40` for `@`. For IP allowlisting, omit `your-username:your-password@`. Keep `local_proxy.py` private. [.gitignore](.gitignore) excludes it from commits by default.

### Check your proxy connection with Python Requests

Run `python check_ip.py` to see the exit IP reported by httpbin. If the pool only permits specific sources, use an approved file for the transfer test below.

<details>
<summary>Python Requests example</summary>

```python
import requests
from local_proxy import PROXY_URL

response = requests.get(
    "https://httpbin.org/ip",
    proxies={"http": PROXY_URL, "https": PROXY_URL},
    timeout=(10, 60),
)
response.raise_for_status()
print(response.json()["origin"])
```

</details>

### Download a video with yt-dlp

Replace the URL with a video you are authorized to download.

```sh
python download.py "https://media.example/clip.mp4"
```

[download.py](download.py) passes the project gateway to [yt-dlp](https://github.com/yt-dlp/yt-dlp) and saves one video to `downloads/`. Choose a source with a combined video and audio stream for this example. If you already use yt-dlp in Python, set its `proxy` option directly.

```python
from yt_dlp import YoutubeDL
from local_proxy import PROXY_URL

with YoutubeDL({"proxy": PROXY_URL, "noplaylist": True, "format": "best"}) as client:
    client.download(["https://media.example/clip.mp4"])
```

### Test proxy download speed with a known file

Use a direct file URL. The example below expects a file of exactly 100 MiB.

```sh
python benchmark.py "https://media.example/sample.mp4" --bytes 104857600
```

[benchmark.py](benchmark.py) includes connection time, streams the file, and reports Mbps after the byte count matches. If you omit `--bytes`, it checks the server’s `Content-Length`. The script discards the data, so use your actual storage pipeline for the 15-minute pilot.

The scripts support `http://`, `https://`, `socks5://`, and `socks5h://` gateways. For deployment, [gateway.py](gateway.py) reads `LUNDPROXY_PROXY_URL` when `local_proxy.py` is absent. See the [high-bandwidth proxy setup guide](https://www.lundproxy.com/developers/products/high-bandwidth-proxy/) for more examples.

## Frequently asked questions

### Does a 10 Gbps proxy give each download 10 Gbps?

No. LundProxy shares project capacity across concurrent workers. A single transfer also depends on the source server, network path, and how quickly your worker can write the file.

### Is unmetered proxy traffic the same as unlimited speed?

No. Unmetered traffic means there is no per-GB charge within the agreed scope. Bandwidth is the amount of data you can transfer per second. A 1 Gbps connection can carry up to 450 GB per hour before overhead and retries.

### Can a high-bandwidth proxy prevent video download timeouts?

More proxy capacity can help if the existing pool is saturated. A slow origin, an expired media URL, or a full disk can still interrupt a transfer. For HTTP 429, respect `Retry-After` and reduce concurrency for that source. For HTTP 407, check your proxy credentials or IP allowlist.

### How much do LundProxy High-Bandwidth Proxies cost?

LundProxy provides a custom quote based on the capacity, sources, and workload you agree on. For a self-service residential plan up to 1 Gbps, see [bandwidth-based residential pricing](https://www.lundproxy.com/unlimited-residential-bandwidth.html).

### Can I test LundProxy with my own video files before buying?

Yes, subject to engineering review. [Request a high-bandwidth proxy evaluation](https://www.lundproxy.com/contact.html?subject=High-Bandwidth%20free%20trial) with a representative mix of short clips and long recordings. Free tests require approval.

## Request a project test

[Contact LundProxy](https://www.lundproxy.com/contact.html?subject=High-Bandwidth%20capacity%20plan&utm_source=github&utm_medium=referral&utm_campaign=high-bandwidth-proxies&utm_content=project-test) with your source domains, file sizes, worker regions, daily volume, and deadline.

**Sample request for the 30 TB batch**

> We need to archive 120,000 licensed clips averaging 250 MB in eight hours. Our current setup completes 12,000 clips per hour. Can we run a pilot to see whether we can reach 15,000?

For setup help, email [support@lundproxy.com](mailto:support@lundproxy.com) or message [@lundproxy on Telegram](https://t.me/lundproxy). Leave out passwords, signed URLs, and private media.
