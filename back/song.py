import mutagen
from mutagen.flac import FLAC as FLAC

TAGS = [
    "tracknumber",
    "title",
    "album",
    "artist"
]

class Song():

    def __init__(self, path: str):
        
        # load in FLAC file
        self.audio = FLAC(path)
        for tag in self.audio:
            print(tag)

    def get_data(self):
        payload = {}
        for tag in TAGS:
            payload[tag] = self.audio[tag]

        return payload