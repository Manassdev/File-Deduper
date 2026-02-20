import sys
import os
from collections import defaultdict

from PySide6.QtWidgets import (
    QApplication, QDialog, QListWidgetItem,
    QMessageBox, QStyle
)
from PySide6.QtCore import QThread, Signal, Qt
from PySide6.QtGui import QIcon, QPixmap

from ui.main_ui import Ui_Dialog
from core.scanner import scan_directory
from core.hasher import get_file_hash
from core.similarity import generate_image_hashes, similarity_score
from send2trash import send2trash


DEMO_FOLDER = r"C:\project testings\FileDeduper_Demo"


# ================= WORKER =================
class ScanWorker(QThread):
    progress = Signal(int)
    fileFound = Signal(str)
    message = Signal(str)
    finished = Signal()

    def __init__(self, folder_path, similarity_threshold):
        super().__init__()
        self.folder_path = folder_path
        self.similarity_threshold = similarity_threshold
        self._is_running = True

    def stop(self):
        self._is_running = False

    def run(self):

        files = scan_directory(self.folder_path)
        total_files = len(files)

        if total_files == 0:
            self.message.emit("No files found.")
            self.finished.emit()
            return

        self.message.emit(f"Files found: {total_files}")
        self.message.emit("")

        size_map = defaultdict(list)

        # ---------- GROUP BY SIZE ----------
        for index, file in enumerate(files):
            if not self._is_running:
                return

            try:
                size = os.path.getsize(file)
                size_map[size].append(file)
            except OSError:
                continue

            self.progress.emit(int((index / total_files) * 30))

        # ---------- EXACT DUPLICATES ----------
        hash_map = defaultdict(list)

        for size, file_list in size_map.items():
            if len(file_list) > 1:
                for file in file_list:
                    file_hash = get_file_hash(file)
                    if file_hash:
                        hash_map[file_hash].append(file)

        for file_hash, file_list in hash_map.items():
            if len(file_list) > 1:

                # Keep newest
                file_list.sort(key=lambda x: os.path.getmtime(x), reverse=True)

                self.message.emit("Exact Duplicate Group:")

                # First file = keep
                self.fileFound.emit(file_list[0])

                # Others auto-selected
                for f in file_list[1:]:
                    self.fileFound.emit(f + "||AUTOSELECT")

                self.message.emit("")

        # ---------- IMAGE SIMILARITY ----------
        image_files = [
            f for f in files
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        image_hash_map = {}

        for file in image_files:
            hashes = generate_image_hashes(file)
            if hashes:
                image_hash_map[file] = hashes

        visited = set()

        for file1 in image_hash_map:
            if file1 in visited:
                continue

            group = [(file1, 100)]
            visited.add(file1)

            for file2 in image_hash_map:
                if file1 != file2 and file2 not in visited:
                    score = similarity_score(
                        image_hash_map[file1],
                        image_hash_map[file2]
                    )

                    if score >= self.similarity_threshold:
                        group.append((file2, score))
                        visited.add(file2)

            if len(group) > 1:
                self.message.emit("Similar Image Group:")
                self.fileFound.emit(group[0][0])
                for img, score in group[1:]:
                    self.fileFound.emit(img + "||AUTOSELECT")
                self.message.emit("")

        self.progress.emit(100)
        self.message.emit("Scan completed.")
        self.finished.emit()


# ================= MAIN WINDOW =================
class MainWindow(QDialog):
    def __init__(self):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.worker = None

        self.ui.similaritySlider.valueChanged.connect(self.update_label)
        self.ui.scanButton.clicked.connect(self.start_scan)
        self.ui.cancelButton.clicked.connect(self.cancel_scan)
        self.ui.deleteButton.clicked.connect(self.delete_selected)

        self.ui.resultsList.itemClicked.connect(self.show_preview)
        self.ui.resultsList.itemChanged.connect(self.update_space_saved)

        self.update_label(self.ui.similaritySlider.value())
        self.ui.progressBar.setValue(0)

    def update_label(self, value):
        self.ui.similarityLabel.setText(f"Similarity: {value}%")

    def start_scan(self):
        self.ui.resultsList.clear()
        self.ui.previewLabel.clear()
        self.ui.progressBar.setValue(0)
        self.ui.scanButton.setEnabled(False)

        threshold = self.ui.similaritySlider.value()

        self.worker = ScanWorker(DEMO_FOLDER, threshold)
        self.worker.progress.connect(self.ui.progressBar.setValue)
        self.worker.fileFound.connect(self.add_file_item)
        self.worker.message.connect(self.add_message)
        self.worker.finished.connect(self.scan_finished)

        self.worker.start()

    def cancel_scan(self):
        if self.worker:
            self.worker.stop()
            self.ui.scanButton.setEnabled(True)
            self.add_message("Scan cancelled.")

    def add_message(self, text):
        item = QListWidgetItem(text)
        item.setFlags(Qt.NoItemFlags)
        self.ui.resultsList.addItem(item)

    def add_file_item(self, file_path):

        auto_select = False

        if "||AUTOSELECT" in file_path:
            file_path = file_path.replace("||AUTOSELECT", "")
            auto_select = True

        item = QListWidgetItem(os.path.basename(file_path))
        item.setData(Qt.UserRole, file_path)

        item.setFlags(item.flags() | Qt.ItemIsUserCheckable)

        if auto_select:
            item.setCheckState(Qt.Checked)
        else:
            item.setCheckState(Qt.Unchecked)

        if file_path.lower().endswith((".jpg", ".jpeg", ".png")):
            pixmap = QPixmap(file_path).scaled(
                64, 64,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            item.setIcon(QIcon(pixmap))
        else:
            item.setIcon(
                self.style().standardIcon(QStyle.StandardPixmap.SP_FileIcon)
            )

        self.ui.resultsList.addItem(item)

    def update_space_saved(self):

        total_size = 0

        for i in range(self.ui.resultsList.count()):
            item = self.ui.resultsList.item(i)

            if item.flags() & Qt.ItemIsUserCheckable:
                if item.checkState() == Qt.Checked:
                    file_path = item.data(Qt.UserRole)
                    if file_path and os.path.isfile(file_path):
                        total_size += os.path.getsize(file_path)

        mb = total_size / (1024 * 1024)
        self.ui.spaceLabel.setText(f"Space to free: {mb:.2f} MB")

    def show_preview(self, item):
        file_path = item.data(Qt.UserRole)

        if file_path and file_path.lower().endswith((".jpg", ".jpeg", ".png")):
            pixmap = QPixmap(file_path).scaled(
                self.ui.previewLabel.width(),
                self.ui.previewLabel.height(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.ui.previewLabel.setPixmap(pixmap)
        else:
            self.ui.previewLabel.setText("No Preview Available")

    def delete_selected(self):

        selected_items = []

        for i in range(self.ui.resultsList.count()):
            item = self.ui.resultsList.item(i)
            if item.flags() & Qt.ItemIsUserCheckable:
                if item.checkState() == Qt.Checked:
                    selected_items.append(item)

        if not selected_items:
            QMessageBox.information(self, "Info", "No files selected.")
            return

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete selected file(s)?\nThey will be moved to Recycle Bin.",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            for item in selected_items:
                file_path = item.data(Qt.UserRole)

                if file_path and os.path.isfile(file_path):
                    send2trash(file_path)
                    item.setText(f"[DELETED] {os.path.basename(file_path)}")
                    item.setCheckState(Qt.Unchecked)

            QMessageBox.information(self, "Success", "Selected files moved to Recycle Bin.")

            self.update_space_saved()

    def scan_finished(self):
        self.ui.scanButton.setEnabled(True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
