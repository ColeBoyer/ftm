import mutagen
from mutagen.flac import FLAC as FLAC

from client.app import app as app


def main():
    audio = FLAC("Z:/music/Fex/Subways of Your Mind.flac")
    for tag in audio:
        print(tag)

    first_file = mutagen.File("Z:/music/Caspian/Dust and Disquiet/Aetenum Vale.flac")
    print(hash(first_file))
    print(first_file["artist"])

    # preloading

    # main event loop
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
