from back.song import Song
from back.song_collection import SongCollection

import mutagen
from mutagen.flac import FLAC as FLAC

type Paths = list[str]

TAGS = [
    "tracknumber",
    "title",
    "album",
    "artist"
]

class BackEnd():

    def __init__(self):
        pass

    def create_tracklist(paths: Paths):

        tracklist = []

        for path in paths:
            # load in FLAC file
            audio = FLAC(path)
            track = {
                "path": path,
                "tracknumber": 0,
                "title": "",
                "album": "",
                "artist": ""
            }
            for tag in audio:
                if tag in TAGS:
                    
                    track[tag] = audio[tag][0]

            tracklist.append(track)

        return tracklist

    def save_tracklist(tracklist):

        for track in tracklist:
            audio = FLAC(track["path"])
            print(track)
            for tag in TAGS:
                audio[tag] = track[tag]
                audio.save()


"""

A track is simply the following dictionary
{
    path: str,
    tracknumber: int,
    title: str,
    album: str,
    artist: str,
}

A tracklist is a list of tracks
[
    track1,
    track2,
    ...,
    trackN
]


                try:
                   audio.add_tags() 
                except mutagen.MutagenError:
                    print(f"Could not add tag {tag}")

"""