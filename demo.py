from tasktimer import TaskTimer
from tasktimer.schedule import next_run
from datetime import datetime

if __name__ == "__main__":
    print("== TaskTimer demo ==")
    t = TaskTimer().start()
    # ほんの少し待つ
    import time; time.sleep(0.05)
    t.stop()
    print(f"Elapsed: {t.elapsed_ms} ms")

    print("== schedule demo ==")
    nr = next_run("0 9 * * *", since=datetime(2025, 10, 2, 8, 59))
    print("Next run at 9:00 daily from 08:59 ->", nr)
