import os
import re
import sys
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QListWidget, 
                             QMessageBox, QFileDialog, QLabel)
from PyQt6.QtGui import QAction


class TimeSearcherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.log_filename = "script18.log"
        self.init_ui()
        self.check_log_file()

    def init_ui(self):
        self.setWindowTitle("Поиск временных меток (Вариант 2)")
        self.resize(600, 400)

        # Главный виджет — список результатов
        self.list_widget = QListWidget()
        self.setCentralWidget(self.list_widget)

        # Создание меню
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("Файл")
        log_menu = menu_bar.addMenu("Лог")

        open_action = QAction("Открыть...", self)
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        export_action = QAction("Экспорт...", self)
        export_action.triggered.connect(self.export_log)
        log_menu.addAction(export_action)

        add_to_log_action = QAction("Добавить в лог", self)
        add_to_log_action.triggered.connect(self.add_to_log)
        log_menu.addAction(add_to_log_action)

        view_log_action = QAction("Просмотр", self)
        view_log_action.triggered.connect(self.view_log)
        log_menu.addAction(view_log_action)

        # Статус-бар
        self.statusBar().show()
        self.status_label_action = QLabel("Готов к работе")
        self.status_label_size = QLabel("")
        self.statusBar().addWidget(self.status_label_action, 60)
        self.statusBar().addWidget(self.status_label_size, 40)

    def check_log_file(self):
        if not os.path.exists(self.log_filename):
            QMessageBox.information(self, "Инфо", "Файл лога не найден. Файл будет создан автоматически")
            with open(self.log_filename, 'w', encoding='utf-8') as f:
                f.write("")

    def format_size(self, size_bytes):
        # Красивое форматирование: разделение пробелами тысяч
        return f"{size_bytes:,}".replace(",", " ") + " байт"

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Открыть текстовый файл", "", "Текстовые файлы (*.txt);;Все файлы (*)")
        if file_path:
            file_size = os.path.getsize(file_path)
            # Шаблон времени: Вариант 2 (ЧЧ:ММ:СС)
            time_pattern = re.compile(r'\b(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d\b')
            search_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    for line_num, line in enumerate(f, 1):
                        for match in time_pattern.finditer(line):
                            res_str = f"[{search_time}] Строка {line_num}, позиция {match.start() + 1} : найдено '{match.group()}'"
                            self.list_widget.addItem(res_str)
                
                self.status_label_action.setText(f"Обработан файл {os.path.basename(file_path)}")
                self.status_label_size.setText(self.format_size(file_size))
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать файл: {e}")

    def export_log(self):
        if self.list_widget.count() == 0:
            QMessageBox.warning(self, "Внимание", "Список пуст! Нечего экспортировать.")
            return

        file_path, _ = QFileDialog.getSaveFileName(self, "Экспорт списка результатов", "", "Текстовые файлы (*.txt)")
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    for i in range(self.list_widget.count()):
                        f.write(self.list_widget.item(i).text() + "\n")
                QMessageBox.information(self, "Успех", "Данные успешно экспортированы!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл: {e}")

    def add_to_log(self):
        if self.list_widget.count() == 0:
            QMessageBox.warning(self, "Внимание", "Список пуст!")
            return

        try:
            with open(self.log_filename, 'a', encoding='utf-8') as f:
                for i in range(self.list_widget.count()):
                    f.write(self.list_widget.item(i).text() + "\n")
            QMessageBox.information(self, "Успех", "Данные добавлены в script18.log")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось записать в лог: {e}")

    def view_log(self):
        reply = QMessageBox.question(self, "Вопрос", 
                                     "Вы действительно хотите открыть лог? Данные последних поисков будут потеряны!",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.clear()
            if os.path.exists(self.log_filename):
                log_size = os.path.getsize(self.log_filename)
                with open(self.log_filename, 'r', encoding='utf-8') as f:
                    for line in f:
                        if line.strip():
                            self.list_widget.addItem(line.strip())
                
                self.status_label_action.setText("Открыт лог")
                self.status_label_size.setText(self.format_size(log_size))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TimeSearcherApp()
    window.show()
    sys.exit(app.exec())
