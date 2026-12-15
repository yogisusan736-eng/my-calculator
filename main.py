
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.08, 0.10, 1)


class CalculatorApp(App):

    def build(self):
        self.expression = ""

        main = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=12
        )

        self.display = Label(
            text="0",
            font_size=48,
            halign="right",
            valign="middle",
            color=(1, 1, 1, 1),
            size_hint=(1, 0.30)
        )

        self.display.bind(
            size=lambda obj, value:
            setattr(obj, "text_size", value)
        )

        main.add_widget(self.display)

        buttons = [
            ["C", "DEL", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="]
        ]

        grid = GridLayout(
            cols=4,
            spacing=8
        )

        for row in buttons:
            for item in row:

                btn = Button(
                    text=item,
                    font_size=27,
                    background_normal="",
                    background_color=(
                        (0.95, 0.55, 0.15, 1)
                        if item in ["+", "-", "*", "/", "="]
                        else (0.22, 0.22, 0.26, 1)
                    )
                )

                btn.bind(on_press=self.click)
                grid.add_widget(btn)

        main.add_widget(grid)

        return main

    def click(self, instance):
        value = instance.text

        if value == "C":
            self.expression = ""

        elif value == "DEL":
            self.expression = self.expression[:-1]

        elif value == "=":
            self.calculate()

        elif value == "%":
            try:
                result = float(self.expression) / 100
                self.expression = str(result)
            except Exception:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""

            self.expression += value

        self.display.text = self.expression or "0"

    def calculate(self):
        try:
            allowed = "0123456789.+-*/() "

            if not self.expression:
                return

            if any(c not in allowed for c in self.expression):
                raise ValueError("Invalid input")

            result = eval(
                self.expression,
                {"__builtins__": {}}
            )

            if not isinstance(result, (int, float)):
                raise ValueError("Invalid result")

            if result == float("inf") or result == float("-inf"):
                raise ValueError("Invalid result")

            self.expression = str(round(result, 8))

        except Exception:
            self.expression = "Error"


CalculatorApp().run()
