# -*- coding: utf-8 -*-
#  help.py: -*- Python -*-  DESCRIPTIVE TEXT.

import os

from PyQt6.QtWidgets import QTextBrowser, QMainWindow
from PyQt6.QtGui import QTextDocument
from PyQt6.QtCore import QUrl

from . import util
from . import helpBA

class textbrowser(QTextBrowser):
    # reimplemented textbrowser that filters out external sources
    # future: launch web browser
    def __init__(self, parent=None, name=None, basePath=None):
        super().__init__(parent)
        self.setSearchPaths([os.path.dirname(basePath)])


    def doSetSource(self, src, type=QTextDocument.ResourceType.UnknownResource):
        s = src.toString()
        if s.startswith(('http://', 'https://')):
            util.launch_browser(s)
            return

        QTextBrowser.doSetSource(self, QUrl(s), type)


class Help(QMainWindow, helpBA.Ui_HelpBA):
    def __init__(self, parent, filename):
        super(Help, self).__init__(parent=parent)
        self.setupUi(self)

        self.setGeometry(100, 50, 800, 600)

        absPath = self.getHelpFile(filename)
        self.textBrowser = textbrowser(self, basePath=absPath)

        self.setCentralWidget(self.textBrowser)
        self.textBrowser.doSetSource(QUrl(absPath))

        self.fwdAvailable = 0
        self.show()


    def exitSlot(self):
        self.close()

    def backSlot(self):
        self.textBrowser.backward()

    def forwardSlot(self):
        self.textBrowser.forward()

    def homeSlot(self):
        self.textBrowser.home()

    def setForwardAvailable(self, bool):
        self.fwdAvailable = bool

    def forwardHandler(self):
        if self.fwdAvailable:
            self.textBrowser.forward()

    def getHelpFile(self, filename):
        f = util.findFile(os.path.join("help", filename))
        return f



