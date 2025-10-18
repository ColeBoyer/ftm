from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QGridLayout


class SongWidget(QWidget):
    def __init__(
        self, path: str, artist="Artist", album="Album", title="Title", track="0"
    ):
        super().__init__()

        self.path = path

        layout = QGridLayout()

        # labels
        path_label = QLabel(f"Path: {path}")
        artist_label = QLabel("Artist")
        album_label = QLabel("Album")
        title_label = QLabel("Title")
        track_label = QLabel("Track#")

        self.artist_text = QLineEdit(artist)
        self.album_text = QLineEdit(album)
        self.title_text = QLineEdit(title)
        self.track_text = QLineEdit(str(track))

        layout.addWidget(path_label, 0, 0, 1, 3)
        layout.addWidget(track_label, 1, 0)
        layout.addWidget(self.track_text, 2, 0)
        layout.addWidget(title_label, 1, 1)
        layout.addWidget(self.title_text, 2, 1)
        layout.addWidget(artist_label, 1, 2)
        layout.addWidget(self.artist_text, 2, 2)
        layout.addWidget(album_label, 1, 3)
        layout.addWidget(self.album_text, 2, 3)

        self.setLayout(layout)

    def get_data(self):
        data = {
            "path": self.path,
            "artist": self.artist_text.text(),
            "album": self.album_text.text(),
            "title": self.title_text.text(),
            "tracknumber": self.track_text.text(),
        }
        return data
