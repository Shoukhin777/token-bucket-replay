# token-bucket-replay

Created and owned by Shoukhin.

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
