
import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.core.text import LabelBase
from kivy.utils import get_color_from_hex

import arabic_reshaper
from bidi.algorithm import get_display

FONT_PATH = os.path.join(
    os.path.dirname(__file__),
    "Vazirmatn-Regular.ttf"
)

LabelBase.register(
    name="Vazir",
    fn_regular=FONT_PATH
)

def fa(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)

Window.clearcolor = get_color_from_hex("#101827")


class Calculator(App):

    def build(self):
        self.expression = ""

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text=fa("آهنگری"),
            font_name="Vazir",
            font_size="30sp",
            color=get_color_from_hex("#F5B942"),
            size_hint_y=0.13
        )
        root.add_widget(title)

        subtitle = Label(
            text=fa("اولین برنامه‌نویسی"),
            font_name="Vazir",
            font_size="16sp",
            color=get_color_from_hex("#FFFFFF"),
            size_hint_y=0.08
        )
        root.add_widget(subtitle)

        self.display = Label(
            text="0",
            font_size="42sp",
            halign="right",
            valign="middle",
            color=get_color_from_hex("#FFFFFF"),
            size_hint_y=0.24
        )
        root.add_widget(self.display)

        grid = GridLayout(cols=4, spacing=9)

        buttons = [
            "C", "⌫", "%", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "−",
            "1", "2", "3", "+",
            "0", ".", "=", " "
        ]

        for item in buttons:
            color = "#26364B"

            if item in ["÷", "×", "−", "+", "="]:
                color = "#F59E0B"
            elif item == "C":
                color = "#D94B55"

            btn = Button(
                text=item,
                font_size="25sp",
                background_normal="",
                background_color=get_color_from_hex(color),
                color=get_color_from_hex("#FFFFFF")
            )

            btn.bind(on_press=self.press)
            grid.add_widget(btn)

        root.add_widget(grid)

        footer = Label(
            text=fa("طراح و برنامه‌نویس: آهنگری"),
            font_name="Vazir",
            font_size="14sp",
            color=get_color_from_hex("#AAB7C8"),
            size_hint_y=0.10
        )
        root.add_widget(footer)

        return root

    def press(self, button):
        value = button.text

        if value == "C":
            self.expression = ""

        elif value == "⌫":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                expression = self.expression.replace("×", "*")
                expression = expression.replace("÷", "/")
                expression = expression.replace("−", "-")

                result = eval(
                    expression,
                    {"__builtins__": {}}
                )

                self.expression = str(result)

            except:
                self.expression = "خطا"

        elif value == "%":
            try:
                self.expression = str(
                    float(self.expression) / 100
                )
            except:
                self.expression = "خطا"

        elif value != " ":
            if self.expression == "خطا":
                self.expression = ""

            self.expression += value

        if self.expression == "خطا":
            self.display.text = fa("خطا")
        else:
            self.display.text = self.expression or "0"


Calculator().run()
