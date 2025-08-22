# calculator.py
# Python 3.x
# PEP8 스타일 가이드 준수

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit
import sys


class Calculator:
    """사칙연산과 보조기능을 수행하는 계산기 클래스"""

    def __init__(self):
        self.reset()

    def reset(self):
        """계산기 상태 초기화"""
        self.current = '0'
        self.operator = None
        self.operand = None

    def input_number(self, num: str):
        """숫자 버튼 입력"""
        if self.current == '0':
            self.current = num
        else:
            self.current += num

    def input_decimal(self):
        """소수점 입력 (중복 입력 방지)"""
        if '.' not in self.current:
            self.current += '.'

    def add(self):
        self._set_operator('add')

    def subtract(self):
        self._set_operator('subtract')

    def multiply(self):
        self._set_operator('multiply')

    def divide(self):
        self._set_operator('divide')

    def _set_operator(self, op: str):
        """연산자와 피연산자 설정"""
        self.operand = float(self.current)
        self.operator = op
        self.current = '0'

    def negative_positive(self):
        """양수 ↔ 음수 변환"""
        if self.current.startswith('-'):
            self.current = self.current[1:]
        else:
            if self.current != '0':
                self.current = '-' + self.current

    def percent(self):
        """백분율 변환"""
        try:
            value = float(self.current) / 100
            self.current = str(value)
        except ValueError:
            self.current = 'Error'

    def equal(self):
        """연산 결과 계산"""
        try:
            if self.operator and self.operand is not None:
                current_value = float(self.current)

                if self.operator == 'add':
                    result = self.operand + current_value
                elif self.operator == 'subtract':
                    result = self.operand - current_value
                elif self.operator == 'multiply':
                    result = self.operand * current_value
                elif self.operator == 'divide':
                    if current_value == 0:
                        self.current = 'Error'
                        return
                    result = self.operand / current_value
                else:
                    return

                self.current = str(result)
                self.operator = None
                self.operand = None
        except Exception:
            self.current = 'Error'

    def get_display(self) -> str:
        """현재 입력값/결과 반환"""
        return self.current


class CalculatorUI(QWidget):
    """PyQt5 UI와 Calculator 클래스 연결"""

    def __init__(self):
        super().__init__()
        self.calc = Calculator()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Calculator')
        self.setFixedSize(300, 400)

        layout = QVBoxLayout()
        self.display = QLineEdit('0')
        self.display.setReadOnly(True)
        self.display.setStyleSheet('font-size: 24px; height: 50px;')
        layout.addWidget(self.display)

        grid = QGridLayout()
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
            ('C', 4, 0), ('+/-', 4, 1), ('%', 4, 2)
        ]

        for text, row, col in buttons:
            button = QPushButton(text)
            button.setStyleSheet('font-size: 18px; height: 40px;')
            button.clicked.connect(lambda checked, t=text: self.on_click(t))
            grid.addWidget(button, row, col)

        layout.addLayout(grid)
        self.setLayout(layout)

    def on_click(self, text: str):
        if text.isdigit():
            self.calc.input_number(text)
        elif text == '.':
            self.calc.input_decimal()
        elif text == '+':
            self.calc.add()
        elif text == '-':
            self.calc.subtract()
        elif text == '*':
            self.calc.multiply()
        elif text == '/':
            self.calc.divide()
        elif text == '=':
            self.calc.equal()
        elif text == 'C':
            self.calc.reset()
        elif text == '+/-':
            self.calc.negative_positive()
        elif text == '%':
            self.calc.percent()

        self.display.setText(self.calc.get_display())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CalculatorUI()
    window.show()
    sys.exit(app.exec_())
