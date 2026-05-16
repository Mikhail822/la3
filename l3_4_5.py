import sys
import re
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QCheckBox, QPushButton, QLabel)


class StringFormatter:
    @staticmethod
    def format_text(text, delimeter=" ", remove_less_than=None, digit_to_star=False, 
                    space_between_chars=False, sort_by_size=False, sort_lexicographically=False):
        
        # Если разделитель — пробел, используем \s+ для обработки множественных пробелов
        split_pattern = r'\s+' if delimeter == " " else re.escape(delimeter)
        words = re.split(split_pattern, text) if text.strip() else []
        words = [w for w in words if w] # Очищаем пустые элементы

        # 1. Удаление слов меньше n букв
        if remove_less_than is not None:
            words = [word for word in words if len(word) >= remove_less_than]

        # 2. Сортировка по размеру слов
        if sort_by_size:
            words.sort(key=len)

        # 3. Сортировка в лексикографическом (алфавитном) порядке
        if sort_lexicographically:
            words.sort()

        # Собираем слова обратно с выбранным разделителем
        result = delimeter.join(words)

        # 4. Замена всех цифр на '*'
        if digit_to_star:
            result = re.sub(r'\d', '*', result)

        # 5. Вставка пробелов между ВСЕМИ символами строки
        if space_between_chars:
            result = " ".join(list(result))

        return result


class FormatterGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("String Formatter GUI")
        self.resize(450, 300)

        layout = QVBoxLayout()

        # Поле ввода текста
        layout.addWidget(QLabel("Исходная строка:"))
        self.input_field = QLineEdit("Пример текста 123 с цифрами")
        layout.addWidget(self.input_field)

        # Разделитель и n букв
        hbox_params = QHBoxLayout()
        hbox_params.addWidget(QLabel("Разделитель:"))
        self.delim_field = QLineEdit(" ")
        self.delim_field.setFixedWidth(40)
        hbox_params.addWidget(self.delim_field)

        hbox_params.addWidget(QLabel("Мин. длина слова (n):"))
        self.n_field = QLineEdit("4")
        self.n_field.setFixedWidth(40)
        hbox_params.addWidget(self.n_field)
        layout.addLayout(hbox_params)

        # Чекбоксы
        self.cb_remove = QCheckBox("Удалить слова меньше n букв")
        self.cb_star = QCheckBox("Заменить цифры на *")
        self.cb_spaces = QCheckBox("Вставить пробелы между всеми символами")
        self.cb_sort_size = QCheckBox("Сортировать слова по размеру")
        self.cb_sort_lex = QCheckBox("Сортировать слова по алфавиту")

        layout.addWidget(self.cb_remove)
        layout.addWidget(self.cb_star)
        layout.addWidget(self.cb_spaces)
        layout.addWidget(self.cb_sort_size)
        layout.addWidget(self.cb_sort_lex)

        # Кнопка пуска
        self.btn_format = QPushButton("Форматировать строку")
        self.btn_format.clicked.connect(self.process_text)
        layout.addWidget(self.btn_format)

        # Результат
        layout.addWidget(QLabel("Результат:"))
        self.output_field = QLineEdit()
        self.output_field.setReadOnly(True)
        layout.addWidget(self.output_field)

        self.setLayout(layout)

    def process_text(self):
        text = self.input_field.text()
        delim = self.delim_field.text() if self.delim_field.text() else " "
        
        try:
            n_val = int(self.n_field.text()) if self.cb_remove.isChecked() else None
        except ValueError:
            n_val = 0

        # Получаем строку, пропущенную через класс-форматтер
        res = StringFormatter.format_text(
            text=text,
            delimeter=delim,
            remove_less_than=n_val,
            digit_to_star=self.cb_star.isChecked(),
            space_between_chars=self.cb_spaces.isChecked(),
            sort_by_size=self.cb_sort_size.isChecked(),
            sort_lexicographically=self.cb_sort_lex.isChecked()
        )
        self.output_field.setText(res)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    gui = FormatterGUI()
    gui.show()
    sys.exit(app.exec())
