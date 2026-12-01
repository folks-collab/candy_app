import os
import sys
import PyQt5
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox
from database import get_best_candy, get_table, save_candy
from window import Ui_MainWindow

pyqt_path = os.path.dirname(PyQt5.__file__)
plugin_path = os.path.join(pyqt_path, "Qt5", "plugins", "platforms")
if not os.path.exists(plugin_path):
    plugin_path = os.path.join(pyqt_path, "Qt", "plugins", "platforms")

os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = plugin_path


class Window(Ui_MainWindow, QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        get_table()

        self.text_fields = [
            self.appearance_input,
            self.fragility_input,
            self.density_input,
            self.filling_taste_input,
            self.glase_taste_input,
        ]
        for field in self.text_fields:
            field.textChanged.connect(self.check_fields)

        self.horizontalSlider.valueChanged.connect(self.set_score)
        self.add_result_btn.clicked.connect(self.add_result)
        self.show_best_result_btn.clicked.connect(self.show_best_result)

        self.set_score(self.horizontalSlider.value())
        self.check_fields()

    def set_score(self, value):
        self.score_label.setText(f"оценка:{value}")

    def check_fields(self):
        result = all(bool(field.text().strip()) for field in self.text_fields)
        self.add_result_btn.setEnabled(result)

    def add_result(self):
        save_candy(
            appearance=self.appearance_input.text().strip(),
            fragility=self.fragility_input.text().strip(),
            density=self.density_input.text().strip(),
            filling_taste=self.filling_taste_input.text().strip(),
            glaze_taste=self.glase_taste_input.text().strip(),
            crispy_wafer=self.checkBox.isChecked(),
            score=self.horizontalSlider.value(),
        )

        for field in self.text_fields:
            field.clear()
        self.checkBox.setChecked(False)
        self.horizontalSlider.setValue(0)
        self.set_score(0)
        self.check_fields()
        self.statusbar.showMessage("Результат добавлен в базу", 3000)

    def show_best_result(self):
        best = get_best_candy()
        if best is None:
            QMessageBox.information(
                self,
                "Лучший результат",
                "В базе данных пока нет записей.",
            )
            return

        appearance, fragility, density, filling_taste, glaze_taste, crispy_wafer, score = best
        wafer_text = "да" if crispy_wafer else "нет"

        QMessageBox.information(
            self,
            "Лучший результат",
            f"Оценка: {score}\n"
            f"Внешний вид: {appearance}\n"
            f"Хрупкость глазури: {fragility}\n"
            f"Плотность начинки: {density}\n"
            f"Вкус начинки: {filling_taste}\n"
            f"Вкус глазури: {glaze_taste}\n"
            f"Хрустящая вафля: {wafer_text}",
        )


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = Window()
    MainWindow.show()
    sys.exit(app.exec_())