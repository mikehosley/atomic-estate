"""In-process wake coordination; durable source must publish queue changes."""
from threading import Condition

class WakeGate:
    def __init__(self):
        self._condition = Condition()
        self._generation = 0
        self._closed = False

    def snapshot(self):
        with self._condition:
            return self._generation

    def notify(self):
        with self._condition:
            self._generation += 1
            self._condition.notify_all()

    def close(self):
        with self._condition:
            self._closed = True
            self._condition.notify_all()

    def wait(self, generation):
        with self._condition:
            self._condition.wait_for(
                lambda: self._closed or self._generation != generation)
            return not self._closed
