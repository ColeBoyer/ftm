import mutagen
from mutagen.flac import FLAC as FLAC


def main():
    print("Hello from ftm!")
    audio = FLAC("Z:/music/Fex/Subways of Your Mind.flac")
    print(audio)

    first_file = mutagen.File("Z:/music/Caspian/Dust and Disquiet/Aetenum Vale.flac")
    print(first_file)
    print(first_file["artist"])
    first_file["artist"] = "Caspian"


if __name__ == "__main__":
    main()


"""

 Goals
 User iterface
 Load music in via interface
 Edit title, album, artist, etc.
 Save edits

"""