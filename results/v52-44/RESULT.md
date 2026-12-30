# Cloud Result: v52-44

- status: **failed**
- finished: 2026-12-30T03:32:05+00:00
- duration: 0.07s
- files: 1

## Files
- `job.py` (10956 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-13/cloud-node-13/results/v52-44/job.py", line 199, in <module>
    SPEC = {"domain": "software_modelscope", "category": "software", "base": "https://modelscope.cn/api/v1/models?PageSize=50&PageNumber={p}", "kind": "json_path", "path": "Data.Models", "regex": {"id": "Path", "title": "Name", "summary": "Description", "url": "Path"}, "fields": {}, "queries": ["models"], "pages": 4, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": "v51 404，云端重试"}
                                                                                                                                                                                                                                                                                                                                        ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```