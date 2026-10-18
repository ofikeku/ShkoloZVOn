import datetime
import threading
import time
from music import MusicHandler
from typing import Optional, Callable


class TimerMusic:
    def __init__(self, time_music_callback: Callable, args: list,
                 list_time_music: list):
        self.list_time_music = list_time_music
        self.thread_music: Optional[threading.Thread] = None
        self.is_running = False
        self.thread_time: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self.time_playing = 60
        self.time_music_callback = time_music_callback
        self.args = args

    def start(self):
        if self.is_running:
            return

        self.is_running = True
        self._stop_event.clear()
        self.thread_time = threading.Thread(target=self._run, daemon=True)
        self.thread_time.start()

    def _run(self):
        index = 0
        while self.is_running:
            if self._stop_event.is_set():
                break

            time.sleep(5)
            print(self.list_time_music)

            timer = f"{datetime.datetime.now().strftime('%H:%M')}"
            print(timer)
            for i in self.list_time_music:
                print(i)
                if i == timer:
                    print(98765432345678987654)
                    if self.time_music_callback:
                        print(123)
                        try:
                            self.time_music_callback(str(MusicHandler().random_music(index)), self.args[1])
                            time.sleep(self.time_playing)
                            index += 1
                        except Exception as e:
                            print(e)

    def stop(self):
        """Останавливает таймер"""
        self.is_running = False
        self._stop_event.set()
