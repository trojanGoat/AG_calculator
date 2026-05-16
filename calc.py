import sys
import math
import re
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLineEdit, QTextEdit, QGridLayout, QLabel)
from PyQt5.QtCore import Qt, pyqtSlot
from PyQt5.QtGui import QFont, QColor, QPalette

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Neon Calc Pro v1.1")
        self.setFixedSize(450, 650)
        self.initUI()
        self.history = []

    def initUI(self):
        # Apply dark neon theme
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #e0e0e0;
                font-family: 'Consolas', 'Segoe UI', sans-serif;
            }
            QLineEdit {
                background-color: #1e1e1e;
                border: 2px solid #00ff41;
                border-radius: 5px;
                padding: 10px;
                font-size: 28px;
                color: #00ff41;
                selection-background-color: #00ff41;
            }
            QTextEdit {
                background-color: #1a1a1a;
                border: 1px solid #333;
                border-radius: 5px;
                color: #888;
                font-size: 14px;
            }
            QPushButton {
                background-color: #252525;
                border: 1px solid #333;
                border-radius: 8px;
                padding: 12px;
                font-size: 18px;
                font-weight: bold;
                min-width: 65px;
            }
            QPushButton:hover {
                background-color: #333;
                border: 1px solid #00ff41;
                color: #00ff41;
            }
            QPushButton#op_btn {
                background-color: #2a2a2a;
                color: #00ff41;
            }
            QPushButton#sci_btn {
                background-color: #1e1e1e;
                color: #00ccff;
                font-size: 15px;
            }
            QPushButton#eq_btn {
                background-color: #00ff41;
                color: #000;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        # History display
        self.history_display = QTextEdit()
        self.history_display.setReadOnly(True)
        self.history_display.setFixedHeight(120)
        layout.addWidget(self.history_display)

        # Main display
        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignRight)
        self.display.setPlaceholderText("0")
        layout.addWidget(self.display)

        # Buttons grid
        grid = QGridLayout()
        grid.setSpacing(10)

        buttons = [
            ('sin', 0, 0, 'sci'), ('cos', 0, 1, 'sci'), ('tan', 0, 2, 'sci'), ('log', 0, 3, 'sci'),
            ('ln', 1, 0, 'sci'), ('sqrt', 1, 1, 'sci'), ('^', 1, 2, 'op'), ('C', 1, 3, 'op'),
            ('(', 2, 0, 'op'), (')', 2, 1, 'op'), ('pi', 2, 2, 'sci'), ('/', 2, 3, 'op'),
            ('7', 3, 0, 'num'), ('8', 3, 1, 'num'), ('9', 3, 2, 'num'), ('*', 3, 3, 'op'),
            ('4', 4, 0, 'num'), ('5', 4, 1, 'num'), ('6', 4, 2, 'num'), ('-', 4, 3, 'op'),
            ('1', 5, 0, 'num'), ('2', 5, 1, 'num'), ('3', 5, 2, 'num'), ('+', 5, 3, 'op'),
            ('0', 6, 0, 'num'), ('.', 6, 1, 'num'), ('e', 6, 2, 'sci'), ('=', 6, 3, 'eq'),
        ]

        for text, r, c, btype in buttons:
            btn = QPushButton(text)
            if btype == 'sci':
                btn.setObjectName("sci_btn")
            elif btype == 'op':
                btn.setObjectName("op_btn")
            elif btype == 'eq':
                btn.setObjectName("eq_btn")
            
            btn.clicked.connect(self.on_click)
            grid.addWidget(btn, r, c)

        layout.addLayout(grid)
        self.setLayout(layout)

    def on_click(self):
        btn = self.sender()
        text = btn.text()

        if text == '=':
            self.calculate()
        elif text == 'C':
            self.display.clear()
        elif text in ['sin', 'cos', 'tan', 'log', 'ln', 'sqrt']:
            self.display.setText(self.display.text() + text + "(")
        else:
            self.display.setText(self.display.text() + text)

    def calculate(self):
        original_expr = self.display.text()
        if not original_expr: return
        
        try:
            eval_expr = self.preprocess_expression(original_expr)
            # Context for evaluation
            safe_dict = {
                "math": math,
                "sin": lambda x: math.sin(math.radians(x)),
                "cos": lambda x: math.cos(math.radians(x)),
                "tan": lambda x: math.tan(math.radians(x)),
                "log": lambda x: math.log10(x),
                "ln": lambda x: math.log(x),
                "sqrt": math.sqrt,
                "pi": math.pi,
                "e": math.e
            }
            
            result = eval(eval_expr, {"__builtins__": None}, safe_dict)
            
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            elif isinstance(result, float):
                result = round(result, 8)
            
            self.display.setText(str(result))
            self.history.append(f"{original_expr} = {result}")
            self.history_display.setText("\n".join(self.history))
            self.history_display.verticalScrollBar().setValue(self.history_display.verticalScrollBar().maximum())
            
        except Exception as e:
            self.display.setText("Error")
            print(f"Error: {e}")

    def preprocess_expression(self, expr):
        # Handle power operator
        expr = expr.replace('^', '**')
        
        # Implicit multiplication cases:
        # Case 1: Number followed by constant (e.g., 2pi -> 2*pi)
        expr = re.sub(r'(\d+)\s*(pi|e)', r'\1*\2', expr)
        
        # Case 2: Constant followed by number (e.g., pi2 -> pi*2)
        expr = re.sub(r'(pi|e)\s*(\d+)', r'\1*\2', expr)
        
        # Case 3: Number followed by function (e.g., 2sin -> 2*sin)
        expr = re.sub(r'(\d+)\s*(sin|cos|tan|log|ln|sqrt)', r'\1*\2', expr)
        
        # Case 4: Closing parenthesis followed by function/number (e.g., )2 -> )*2)
        expr = re.sub(r'(\))\s*(\d+|sin|cos|tan|log|ln|sqrt|pi|e)', r'\1*\2', expr)
        
        # Case 5: Constant/Number followed by opening parenthesis (e.g., 2( -> 2*( )
        expr = re.sub(r'(\d+|pi|e)\s*(\()', r'\1*\2', expr)
        
        return expr

if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec_())
