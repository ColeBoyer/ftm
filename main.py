from mutagen.flac import FLAC as FLAC

from front import app as app
from front.view import View



def main():
    audio = FLAC("Z:/music/Fex/Subways of Your Mind.flac")
    for tag in audio:
        pass
        # print(tag)

    # view stuff
    view = View()
    view.show()
    app.exec()

    # clean up


if __name__ == "__main__":
    main()


"""

 First Goals
 User iterface
 Load music in via interface
 Edit title, album, artist, etc.
 Save edits

 Second Goals
 Make it simpler
 - Add album info as separate section
    - Artist
    - Album
    - Release Date

"""
