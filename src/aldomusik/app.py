import sys
from PySide6.QtCore import QUrl, Qt
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView

class BunkerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ALDO MUSIK | LIVE")
        self.resize(450, 800)

        self.web = QWebEngineView()
        self.web.setUrl(QUrl("https://aldofloresvisual-sketch.github.io/README.md/"))
        
        self.web.setZoomFactor(1.1)
        self.setCentralWidget(self.web)

def main():
    app = QApplication(sys.argv)
    window = BunkerApp()
    window.show()
    return app.exec()

if __name__ == "__main__":
    main()
