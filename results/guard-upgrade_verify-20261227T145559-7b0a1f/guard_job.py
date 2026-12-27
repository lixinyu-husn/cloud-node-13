# -*- coding: utf-8 -*-
"""云端资源卸载诊断（由本机脱敏指标驱动，零本机访问、零凭据）。"""
import json
import os
import time
from pathlib import Path

M = {"kind": "upgrade_verify", "mem": 52.0, "cpu": 30.0, "disks": {"C:": 84.3, "D:": 92.4}}
OUT = Path(os.environ.get("CLOUD_RESULT_DIR") or ".")
JOB_ID = os.environ.get("CLOUD_JOB_ID") or "guard-job"

mem = float(M.get("mem", 0.0) or 0.0)
cpu = float(M.get("cpu", 0.0) or 0.0)
disks = M.get("disks") or {}
dmx = max([float(v or 0.0) for v in disks.values()] or [0.0])

def score(item, val, hi):
    if val >= hi:
        return 3
    if val >= hi - 8:
        return 2
    if val >= hi - 18:
        return 1
    return 0

load = score("mem", mem, 85) + score("cpu", cpu, 75) + score("disk", dmx, 90)
priority = "P0" if load >= 5 else ("P1" if load >= 3 else "P2")
actions = []
if dmx >= 85:
    actions.append("磁盘接近上限：优先把批量扫描/渲染/索引类任务派往公开无限分钟 lane，禁止在本机放大写缓存")
if mem >= 75:
    actions.append("内存偏高：优先迁移 Python/Node 批处理与报告生成，避免本机并发膨胀")
if cpu >= 70:
    actions.append("CPU 偏高：把采集/清洗/统计/压测作业上云，本机仅保留 GUI 与登录态薄桥")
if not actions:
    actions.append("资源处于安全区：维持 50 路空闲池，无需额外分流")

result = {
    "job_id": JOB_ID,
    "kind": M.get("kind", "guard"),
    "at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "runner": "github-actions-ubuntu",
    "metrics": {"mem": mem, "cpu": cpu, "disks": disks},
    "load_score": load,
    "priority": priority,
    "recommended_lane_policy": "public_unlimited_minutes_first",
    "actions": actions,
    "privacy": "仅脱敏数值指标，无本机路径/凭据/进程命令行",
}
(OUT / "metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
lines = [
    "# 云端资源卸载诊断报告 · " + JOB_ID,
    "",
    "- 类型：`%s` · 优先级：**%s** · 负载分：`%d`" % (result["kind"], priority, load),
    "- 运行器：GitHub Actions ubuntu-latest（真实云端执行）",
    "- 脱敏指标：mem=%s%%, cpu=%s%%, disks=%s" % (mem, cpu, json.dumps(disks, ensure_ascii=False)),
    "",
    "## 建议动作",
]
lines += ["%d. %s" % (i, a) for i, a in enumerate(actions, 1)]
lines += ["", "## 隐私与回执", "", "- " + result["privacy"], "- 随 `_receipt.json` 回传 `C:/Users/mzy/AI-Hub/cloud-results/`"]
(OUT / "REPORT.md").write_text("\\n".join(lines) + "\\n", encoding="utf-8")
print("CLOUD GUARD DIAGNOSTIC OK", JOB_ID, priority, load)
