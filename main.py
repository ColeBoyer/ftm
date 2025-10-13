import mutagen
from mutagen.flac import FLAC as FLAC

from front import app as app
from front.view import View

from back.song import Song
from back.song_collection import SongCollection
from back.backend import BackEnd


def main():
    audio = FLAC("Z:/music/Fex/Subways of Your Mind.flac")
    for tag in audio:
        pass
        #print(tag)

    first_file = mutagen.File("Z:/music/Caspian/Dust and Disquiet/Aetenum Vale.flac")
    #print(first_file["artist"])

    #view stuff
    view = View()
    view.show()
    app.exec()

    # clean up


if __name__ == "__main__":
    main()


"""

 Goals
 User iterface
 Load music in via interface
 Edit title, album, artist, etc.
 Save edits

"""
