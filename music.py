import random
import os
from pathlib import Path


class MusicHandler:
    def __init__(self):
        assets_dir = os.getenv("FLET_ASSETS_DIR", "assets")
        self.path_music = Path(assets_dir) / "music"
        print(self.path_music)
        self.list_music = []
        print(self.path_music.is_dir())
        if self.path_music.is_dir():
            for file in self.path_music.iterdir():
                print(type(file))
                self.list_music.append(file)

    # def random_music(self):
    #     print(self.list_music, 10)
    #     random.shuffle(self.list_music)
    #     return self.list_music[0]

    def random_music(self, index):
        print(self.list_music, 10)
        print("index", index, index % 2)
        return self.list_music[index % 2]
