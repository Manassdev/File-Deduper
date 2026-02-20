# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QListWidget,
    QListWidgetItem, QProgressBar, QPushButton, QSizePolicy,
    QSlider, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(643, 417)
        self.similaritySlider = QSlider(Dialog)
        self.similaritySlider.setObjectName(u"similaritySlider")
        self.similaritySlider.setGeometry(QRect(160, 50, 160, 16))
        self.similaritySlider.setMinimum(49)
        self.similaritySlider.setMaximum(100)
        self.similaritySlider.setValue(90)
        self.similaritySlider.setOrientation(Qt.Orientation.Horizontal)
        self.similarityLabel = QLabel(Dialog)
        self.similarityLabel.setObjectName(u"similarityLabel")
        self.similarityLabel.setGeometry(QRect(80, 50, 49, 16))
        self.scanButton = QPushButton(Dialog)
        self.scanButton.setObjectName(u"scanButton")
        self.scanButton.setGeometry(QRect(70, 90, 81, 26))
        self.resultsList = QListWidget(Dialog)
        self.resultsList.setObjectName(u"resultsList")
        self.resultsList.setGeometry(QRect(50, 180, 191, 151))
        self.progressBar = QProgressBar(Dialog)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(160, 140, 87, 24))
        self.progressBar.setMinimumSize(QSize(87, 24))
        self.progressBar.setValue(0)
        self.cancelButton = QPushButton(Dialog)
        self.cancelButton.setObjectName(u"cancelButton")
        self.cancelButton.setGeometry(QRect(160, 90, 91, 26))
        self.deleteButton = QPushButton(Dialog)
        self.deleteButton.setObjectName(u"deleteButton")
        self.deleteButton.setGeometry(QRect(260, 90, 101, 31))
        self.previewLabel = QLabel(Dialog)
        self.previewLabel.setObjectName(u"previewLabel")
        self.previewLabel.setGeometry(QRect(360, 190, 300, 300))
        self.previewLabel.setMinimumSize(QSize(300, 300))
        self.previewLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.spaceLabel = QLabel(Dialog)
        self.spaceLabel.setObjectName(u"spaceLabel")
        self.spaceLabel.setGeometry(QRect(440, 50, 49, 16))
        self.progressBar.raise_()
        self.similaritySlider.raise_()
        self.similarityLabel.raise_()
        self.scanButton.raise_()
        self.resultsList.raise_()
        self.cancelButton.raise_()
        self.deleteButton.raise_()
        self.previewLabel.raise_()
        self.spaceLabel.raise_()

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.similarityLabel.setText(QCoreApplication.translate("Dialog", u"Similarity: 90%", None))
        self.scanButton.setText(QCoreApplication.translate("Dialog", u" Scan", None))
        self.cancelButton.setText(QCoreApplication.translate("Dialog", u" Cancel Scan", None))
        self.deleteButton.setText(QCoreApplication.translate("Dialog", u" Delete Selected", None))
        self.previewLabel.setText(QCoreApplication.translate("Dialog", u"Preview", None))
        self.spaceLabel.setText(QCoreApplication.translate("Dialog", u"Space to free: 0 MB", None))
    # retranslateUi

