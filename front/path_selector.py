from PySide6.QtWidgets import QWidget, QFileDialog

from back.backend import BackEnd

class PathSelector():

    def __init__(self, fn_rebuild):
        self.filenames = []

        self.dialog = QFileDialog()
        self.dialog.setFileMode(QFileDialog.FileMode.ExistingFiles)
        self.dialog.setViewMode(QFileDialog.ViewMode.List)
        self.dialog.setNameFilters({"*.FLAC"})
        self.dialog.setWindowTitle("Select FLAC files...")

        self.fn_rebuild = fn_rebuild

    def getFilenames(self):
        return self.filenames

    def openDialog(self):
        if self.dialog.exec():
            self.filenames = self.dialog.selectedFiles()

    def trigger(self):
        print("Triggered")
        self.openDialog()

        self.filenames = self.getFilenames()

        tracklist = BackEnd.create_tracklist(self.filenames)
        self.fn_rebuild(tracklist)
