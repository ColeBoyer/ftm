from back.song import Song

type SongList = list[Song]

class SongCollection():

    def __init__(self, tracklist: SongList):
        pass
        self.tracklist = tracklist

    def get_data(self):
        payload = []
        for track in self.tracklist:
            payload.append(track.get_data())

        return payload