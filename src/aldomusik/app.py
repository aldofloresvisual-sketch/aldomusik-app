import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
import locale
from .translations import STRINGS

class AldoMusik(toga.App):
    def startup(self):
        # 1. Detectar idioma del sistema
        try:
            sys_lang = locale.getdefaultlocale()[0]
        except:
            sys_lang = 'en'

        # 2. Asignar idioma (Default: Inglés Británico)
        self.user_lang = 'en-gb'
        if sys_lang:
            if sys_lang.startswith('es'): self.user_lang = 'es'
            elif sys_lang.startswith('de'): self.user_lang = 'de'
            elif sys_lang.startswith('ru'): self.user_lang = 'ru'
            elif sys_lang.startswith('zh'): self.user_lang = 'zh'
            elif sys_lang.startswith('ja'): self.user_lang = 'ja'

        self.texts = STRINGS[self.user_lang]

        # 3. Interfaz del Búnker
        main_box = toga.Box(style=Pack(direction=COLUMN))

        # El WebView (Tu portal de música)
        self.webview = toga.WebView(url="https://aldofloresvisual-sketch.github.io/README.md/", style=Pack(flex=1))
            style=Pack(flex=1)
        )

        # El botón de descarga dinámico
        self.btn_download = toga.Button(
            self.texts['btn_download'],
            on_press=self.handle_download,
            style=Pack(padding=10)
        )

        main_box.add(self.webview)
        main_box.add(self.btn_download)

        self.main_window = toga.MainWindow(title=self.texts['title'])
        self.main_window.content = main_box
        self.main_window.show()

    def handle_download(self, widget):
        self.main_window.info_dialog(
            self.texts['title'], 
            "Redirigiendo al portal..."
        )

def main():
    return AldoMusik()