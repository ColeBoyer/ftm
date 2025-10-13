from PySide6.QtWidgets import QWidget, QVBoxLayout

from front.song import SongWidget

class CollectionWidget(QWidget):
    def __init__(self, song_widgets=[]):
        super().__init__()

        layout = QVBoxLayout()

        self.songs = song_widgets

        for song in self.songs:
            layout.addWidget(song)

        self.setLayout(layout)

    def get_data(self):
        data = []
        for song in self.songs:
            data.append(song.get_data())

        return data