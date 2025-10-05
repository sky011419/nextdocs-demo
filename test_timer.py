from tasktimer.timer import TaskTimer

def test_elapsed_non_negative():
    t = TaskTimer().start().stop()
    assert t.elapsed_ms >= 0
