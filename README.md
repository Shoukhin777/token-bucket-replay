# token-bucket-replay

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Model how a token-bucket traffic policer admits or rejects bursts using exact integer accounting.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Timestamped byte events, rate and burst capacity |
| Output | Admission decisions and token-bucket replay |
| Limits | Offline policing model, not actual packet shaping or router configuration. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py traffic.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Networking #Python #RateLimiting #Simulation #TrafficShaping #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Replay burst-limited traffic admission using an exact integer token-bucket model.

## Usage (Python 3.10+)

```sh
python tool.py traffic.json
python -m unittest -v
```

Example JSON input:

```json
{
  "rate_bytes_per_second": 1000,
  "burst_bytes": 1500,
  "events": [
    {
      "at_ms": 0,
      "bytes": 1000
    },
    {
      "at_ms": 100,
      "bytes": 1000
    },
    {
      "at_ms": 1000,
      "bytes": 1000
    }
  ]
}
```

The bucket starts full at the first event. Refill occurs at a constant integer byte-per-second rate up to the configured burst capacity. Events use nondecreasing integer milliseconds, and equal timestamps preserve input order. Integer milli-byte accounting avoids floating point drift. An event is admitted only when its entire byte count fits; denied events consume no tokens. This is a policer simulation (drop/admit), not a shaping queue or actual router performance model. No networking or traffic generation is performed. Do not publish real traffic traces.

## License
MIT. See LICENSE.
