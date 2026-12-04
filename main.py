import sys
import traceback
from PyQt6.QtWidgets import QApplication, QMessageBox

from apps.link_converter.link_converter_window import LinkConverterWindow
from core.updater import schedule_update_check


def global_exception_handler(exc_type, exc_value, exc_traceback):
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    print(err_msg)
    if QApplication.instance():
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Error Fatal")
        msg.setText("Ocurrió un error inesperado.")
        msg.setDetailedText(err_msg)
        msg.exec()


sys.excepthook = global_exception_handler


def main():
    app = QApplication(sys.argv)
    window = LinkConverterWindow()
    window.show()
    schedule_update_check(window)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
