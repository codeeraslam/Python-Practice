"""Desktop calculator. Run with: python calculator.py"""
import ast
import math
import operator
import re
import tkinter as tk

OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
       ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.UAdd: operator.pos, ast.USub: operator.neg}
NUMBER = r"(\d+\.?\d*(?:e[+-]?\d+)?|\.\d+)"


def calculate(text):
    """Safely evaluate an arithmetic expression (no eval)."""
    text = text.replace("×", "*").replace("÷", "/").replace("−", "-")
    text = re.sub(r"(?<![\d.])0+(?=\d)", "", text)   # 007 -> 7
    text = re.sub(NUMBER + "%", r"(\1/100)", text)   # 50% -> 0.5

    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.operand))
        raise ValueError("Invalid expression")

    result = walk(ast.parse(text, mode="eval").body)
    if not math.isfinite(result):
        raise OverflowError
    return "0" if result == 0 else f"{result:.12g}"


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("340x500")
        self.minsize(280, 420)
        self.configure(bg="#20303a")
        self.expression = ""
        self.done = False
        self.shown = tk.StringVar(value="0")
        self.preview = tk.StringVar()

        for var, size, row in ((self.preview, 14, 0), (self.shown, 30, 1)):
            tk.Label(self, textvariable=var, anchor="e", font=("Segoe UI", size),
                     bg="#cfe0d4", fg="#14231c", padx=14, width=1
                     ).grid(row=row, column=0, columnspan=4, sticky="nsew")

        layout = [["C", "⌫", "%", "÷"],
                  ["7", "8", "9", "×"],
                  ["4", "5", "6", "−"],
                  ["1", "2", "3", "+"],
                  ["±", "0", ".", "="]]
        for r, keys in enumerate(layout, start=2):
            for c, key in enumerate(keys):
                color = "#f2a93b" if key == "=" else (
                    "#47606e" if key in "C⌫%÷×−+" else "#eef2f3")
                # Labels keep their colors on every operating system
                button = tk.Label(self, text=key, font=("Segoe UI", 18),
                                  bg=color, cursor="hand2",
                                  fg="white" if color == "#47606e" else "#14231c")
                button.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)
                button.bind("<Button-1>", lambda e, k=key: self.press(k))

        for c in range(4):
            self.columnconfigure(c, weight=1, uniform="col")
        for r in range(7):
            self.rowconfigure(r, weight=1)
        self.bind("<Key>", self.on_key)

    def on_key(self, event):
        special = {"Return": "=", "KP_Enter": "=", "BackSpace": "⌫", "Escape": "C"}
        key = special.get(event.keysym) or {"*": "×", "/": "÷", "-": "−"}.get(
            event.char, event.char)
        if key and key in "0123456789.+−×÷%=C⌫":
            self.press(key)

    def press(self, key):
        if key == "=":
            if not self.expression:
                return
            try:
                result = calculate(self.expression)
            except ZeroDivisionError:
                return self.preview.set("Cannot divide by zero")
            except (SyntaxError, ValueError, OverflowError):
                return self.preview.set("Check the expression")
            self.preview.set(self.expression + " =")
            self.expression, self.done = result, True
            self.shown.set(result)
            return

        if key == "C":
            self.expression = ""
        elif key == "⌫":
            self.expression = self.expression[:-1]
        elif key == "±":
            if self.expression.startswith("-(") and self.expression.endswith(")"):
                self.expression = self.expression[2:-1]
            elif self.expression:
                self.expression = f"-({self.expression})"
        else:
            if self.done and key in "0123456789.":
                self.expression = ""
            self.expression += key
        self.done = False
        self.shown.set(self.expression[-18:] or "0")
        try:  # live result while typing
            self.preview.set(calculate(self.expression))
        except (SyntaxError, ValueError, ArithmeticError):
            self.preview.set("")


if __name__ == "__main__":
    Calculator().mainloop()