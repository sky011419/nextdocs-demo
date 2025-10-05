from __future__ import annotations
import time
from dataclasses import dataclass, field
from typing import Optional

def now_ts() -> float:
    """現在のエポック秒（float）を返します。

    Returns:
        float: time.time() のラッパー。テストの差し替え容易性のため関数に分離。
    """
    return time.time()

@dataclass
class TaskTimer:
    """タスクの経過時間を計測する小さなタイマー。

    Examples:
        >>> t = TaskTimer().start()
        >>> _ = t.stop()
        >>> t.elapsed_ms >= 0
        True
    """
    started_at: Optional[float] = None
    stopped_at: Optional[float] = None
    _running: bool = field(default=False, init=False)

    def start(self) -> "TaskTimer":
        """タイマーを開始。既に開始済みなら何もしません。"""
        if not self._running:
            self.started_at = now_ts()
            self._running = True
        return self

    def stop(self) -> "TaskTimer":
        """タイマーを停止。開始前に呼ぶと 0ms 扱い。"""
        if self._running:
            self.stopped_at = now_ts()
            self._running = False
        return self

    @property
    def elapsed_ms(self) -> int:
        """経過時間（ミリ秒）を返します。実行中なら「今 - start」。"""
        if self.started_at is None:
            return 0
        end = now_ts() if self._running and self.stopped_at is None else self.stopped_at or self.started_at
        return int((end - self.started_at) * 1000)

    def reset(self) -> None:
        """開始・停止時刻をクリアしてリセット。"""
        self.started_at = None
        self.stopped_at = None
        self._running = False
