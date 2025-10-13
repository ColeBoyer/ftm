import mutagen
import json
from mutagen.flac import FLAC as FLAC

def main():
    print("Hello from ftm!")
    audio = FLAC("Z:/music/Fex/Subways of Your Mind.flac")
    print(audio)

    first_file = mutagen.File("Z:/music/Caspian/Dust and Disquiet/Aetenum Vale.flac")
    print(first_file)
    print(first_file["artist"])
    first_file["artist"] = u"Caspian"
    #first_file.save()

    #print(first_file)
    #first_file.info.pprint()


if __name__ == "__main__":
    main()
