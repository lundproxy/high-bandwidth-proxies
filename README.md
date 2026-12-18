# High-Bandwidth Proxies for Video Downloads

<a href="https://www.lundproxy.com/contact.html"><img src="assets/video-banner.png" width="100%" alt="LundProxy offers 10 Gbps+ project capacity for qualified workloads. Contact sales."></a>

<a href="#connect-your-first-worker"><img src="assets/get-started.png" width="131" alt="Get started"></a>
<a href="https://www.lundproxy.com/developers/products/high-bandwidth-proxy/"><img src="assets/documentation.png" width="160" alt="Documentation"></a>
<a href="https://www.lundproxy.com/app/"><img src="assets/dashboard.png" width="128" alt="Dashboard"></a>
<a href="https://www.lundproxy.com/high-bandwidth-proxy.html#plans"><img src="assets/calculator.png" width="185" alt="Capacity calculator"></a>
<a href="https://t.me/lundproxy"><img src="assets/telegram.png" width="117" alt="Telegram"></a>

[LundProxy High-Bandwidth Proxies](https://www.lundproxy.com/high-bandwidth-proxy.html) help you download video, audio and image datasets on a deadline. Qualified projects can share **10 Gbps or more across workers** with unmetered traffic within the agreed plan. Each file’s speed depends on the source, route and client.

Use these Python examples to [check your exit IP](#connect-your-first-worker), [download a video with yt-dlp](#download-a-video), or [measure a file transfer](#measure-a-file-transfer).

## Connect your first worker

Run these commands from the example directory. The examples were tested with Python 3.12. On Windows, you can use `py` in place of `python`.

```sh
python -m pip install -r requirements.txt
```

Create **`local_proxy.py`** beside [check_ip.py](check_ip.py). Replace the entire placeholder with the proxy URL assigned to your project, including its port.

```python
PROXY_URL = "http://your-username:your-password@your-gateway.example:PORT"
```

Use the proxy password and the exact username supplied for your project. Percent-encode special characters in each credential, such as `%40` for `@`. For IP allowlisting, omit `your-username:your-password@`. Keep this file private. Git ignores it by default.

Run the connection check with [Requests](https://requests.readthedocs.io/en/latest/user/advanced/#proxies).

```sh
python check_ip.py
```

The script asks `https://httpbin.org/ip` which IP it sees. Expect output like `Exit IP: 192.0.2.10`. If your project only permits specific sources, skip this check and test an approved file below.

<details>
<summary>Use the proxy in your own Python script</summary>

Pass the same project URL to Requests for both HTTP and HTTPS destinations.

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

<details>
<summary>Other gateway and configuration options</summary>

Use the scheme your project supports. The examples accept `http://`, `https://`, `socks5://` and `socks5h://`. With `socks5h://`, the proxy resolves the destination hostname.

For an existing deployment, omit `local_proxy.py` and supply the full URL through `LUNDPROXY_PROXY_URL`. [gateway.py](gateway.py) stops if neither is configured.

</details>

## Download a video

Replace the example URL with a video you own or have permission to download. Follow the source's terms and rate limits.

```sh
python download.py "https://media.example/clip.mp4"
```

[download.py](download.py) passes the project URL to yt-dlp, requests a single file with video and audio, and saves it in `downloads/`. It leaves existing files in place. If the source only offers separate tracks, choose a combined sample for this test.

## Measure a file transfer

Use a **direct file URL** from your workload. For a known 100 MiB file, supply its exact size in bytes.

```sh
python benchmark.py "https://media.example/sample.mp4" --bytes 104857600
```

Example output for a two-second transfer

```text
104,857,600 bytes in 2.000 s | 419.43 Mbps
```

[benchmark.py](benchmark.py) streams the file and discards each chunk. It reports a rate only after the byte count matches. Omit `--bytes` to use the server's `Content-Length`. The timer includes connection setup and transfer time. For a production test, also verify checksums or decode the media and include storage time.

### Can the whole batch finish on time?

Divide the total bits in the files you need to keep by the seconds available. These estimates use decimal TB and Gbps.

| Dataset | Window | Minimum average across workers |
| --- | ---: | ---: |
| 5 TB of images | 8 hours | 1.39 Gbps |
| 25 TB of audio | 12 hours | 4.63 Gbps |
| 100 TB of video | 24 hours | 9.26 Gbps |

Run a representative batch and divide the validated bytes stored across all workers by the total elapsed time. Multiply by eight to get bits per second. Include time spent retrying failed files, and count each completed file once.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| HTTP 407 | Confirm the project gateway, port, proxy credentials and any IP allowlist. |
| HTTP 429 | Pause for the source's `Retry-After` interval and reduce concurrency. |
| HTML or a size mismatch | Check the direct file URL, its expiry and the expected byte count. |
| More workers make little difference | Compare source response times, retries, worker CPU and storage throughput. |

For a [capacity review](https://www.lundproxy.com/contact.html), share representative public sources, file sizes, daily volume, worker regions and your deadline. Leave out credentials and signed URLs.
