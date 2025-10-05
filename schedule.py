from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List

@dataclass
class CronField:
    values: List[int]

def _expand(field: str, *, min_v: int, max_v: int) -> CronField:
    """`*`, `a-b`, `a,b,c` の簡易構文のみをサポートして展開。"""
    values: List[int] = []
    if field == "*":
        values = list(range(min_v, max_v + 1))
    elif "-" in field:
        a, b = field.split("-", 1)
        values = list(range(int(a), int(b) + 1))
    else:
        values = [int(x) for x in field.split(",")]
    return CronField(sorted(set(values)))

def parse(cron: str):
    """`m h dom mon dow` の5フィールドを簡易パース。

    Args:
        cron: 例 "0 9 * * *"（毎日9:00）
    Returns:
        tuple[CronField, CronField, CronField, CronField, CronField]
    """
    m, h, dom, mon, dow = cron.split()
    return (
        _expand(m, min_v=0, max_v=59),
        _expand(h, min_v=0, max_v=23),
        _expand(dom, min_v=1, max_v=31),
        _expand(mon, min_v=1, max_v=12),
        _expand(dow, min_v=0, max_v=6),
    )

def next_run(cron: str, *, since: datetime | None = None) -> datetime:
    """次回実行時刻（最短）を返す。厳密実装ではなく学習用。"""
    since = since or datetime.now()
    minute, hour, dom, mon, dow = parse(cron)

    t = since.replace(second=0, microsecond=0) + timedelta(minutes=1)
    for _ in range(366 * 24 * 60):  # 一年分の探索上限
        if (t.minute in minute.values and
            t.hour in hour.values and
            t.day in dom.values and
            t.month in mon.values and
            t.weekday() in dow.values):
            return t
        t += timedelta(minutes=1)
    raise ValueError("No run time found within a year (demo implementation).")
