from PySide6.QtWidgets import (
    QWidget,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QScrollArea,
)

from front.song import SongWidget
from front.collection import CollectionWidget
from front.path_selector import PathSelector

from back.backend import BackEnd


class View(QMainWindow):
    def __init__(self):
        super().__init__()

        # initialize internal state

        # select files
        self.path_selector = PathSelector(self.rebuild)
        self.select_files_button = QPushButton("Select FLAC files...")
        self.select_files_button.clicked.connect(self.path_selector.trigger)

        # collection
        track_list = [SongWidget(path="") for x in range(0, 10)]
        self.collection = CollectionWidget(song_widgets=track_list)
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.collection)

        # save files
        self.save_files_button = QPushButton("Save FLAC files...")
        self.save_files_button.clicked.connect(
            lambda: BackEnd.save_tracklist(self.collection.get_data())
        )

        # construct container
        container = QWidget()
        container_layout = QVBoxLayout()
        container_layout.addWidget(self.select_files_button)
        container_layout.addWidget(self.scroll_area)
        container_layout.addWidget(self.save_files_button)
        container.setLayout(container_layout)

        self.setCentralWidget(container)

    def build_tracklist(self, tracklist=None):
        tracklist_widgets = []
        for track in tracklist:
            song = SongWidget(
                track["path"],
                artist=track["artist"],
                album=track["album"],
                title=track["title"],
                track=track["tracknumber"],
            )
            tracklist_widgets.append(song)

        collection = CollectionWidget(song_widgets=tracklist_widgets)
        return collection

    def rebuild(self, tracklist=None):
        for track in tracklist:
            print(track)

        # construct container
        container = QWidget()
        container_layout = QVBoxLayout()
        container_layout.addWidget(self.select_files_button)
        self.collection = self.build_tracklist(tracklist=tracklist)
        self.scroll_area.setWidget(self.collection)
        container_layout.addWidget(self.scroll_area)
        container_layout.addWidget(self.save_files_button)
        container.setLayout(container_layout)

        self.setCentralWidget(container)

    def get_data(self):
        return self.collection.get_data()
