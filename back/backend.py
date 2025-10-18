
from mutagen.flac import FLAC as FLAC

type Paths = list[str]

TAGS = [
    "tracknumber",
    "title",
    "album",
    "artist",
]

HARMFUL_TAGS = ["id3v2_priv.com.apple.streaming.transportstreamtimestamp"]


class BackEnd:
    def __init__(self):
        pass

    def create_tracklist(paths: Paths):
        tracklist = []

        for path in paths:
            # load in FLAC file
            audio = FLAC(path)
            print("----------")
            print(audio)
            print("----------")
            track = {
                "path": path,
                "tracknumber": 0,
                "title": "",
                "album": "",
                "artist": "",
            }
            for tag in audio:
                if tag in TAGS:
                    track[tag] = audio[tag][0]

            tracklist.append(track)

        print("Loading complete!")
        return tracklist

    def save_tracklist(tracklist):
        for track in tracklist:
            audio = FLAC(track["path"])

            # Save normal tags
            for tag in TAGS:
                audio[tag] = track[tag]

            # Overwrite harmful tags
            for tag in HARMFUL_TAGS:
                if tag in audio:
                    print(f"Deleting {tag}")
                    del audio[tag]

            print(audio.pprint())
            audio.save()

        print("Saving complete!")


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
