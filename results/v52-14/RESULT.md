# Cloud Result: v52-14

- status: **failed**
- finished: 2026-12-30T03:30:34+00:00
- duration: 0.05s
- files: 1

## Files
- `job.py` (11111 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-13/cloud-node-13/results/v52-14/job.py", line 199, in <module>
    SPEC = {"domain": "news_gdelt", "category": "text", "base": "https://api.gdeltproject.org/api/v2/doc/doc?query={q}&mode=artlist&format=json&maxrecords=100&timespan=1y", "kind": "json_path", "path": "articles", "regex": {"id": "url", "title": "title", "summary": "seendate", "url": "url", "author": "domain"}, "fields": {}, "queries": ["artificial intelligence", "machine learning", "open source", "climate", "quantum", "robotics", "biotech", "cybersecurity", "space", "medicine"], "pages": 1, "cloud": true, "bot": true, "prefix": "", "opts": {}, "note": ""}
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```