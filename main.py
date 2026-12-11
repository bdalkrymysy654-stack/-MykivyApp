
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.utils import get_color_from_hex
from arabic_reshaper import reshape
from bidi.algorithm import get_display
import os

# البحث عن خط عربي داخل Android

font_paths = [
    "/system/fonts/NotoNaskhArabicUI-Regular.ttf",
    "/system/fonts/NotoNaskhArabic-Regular.ttf",
    "/system/fonts/NotoSansArabic-Regular.ttf",
    "/system/fonts/DroidSansArabic.ttf"
]

FONT = None

for path in font_paths:
    if os.path.exists(path):
        FONT = path
        break

if FONT is None:
    raise FileNotFoundError(
        "لم يتم العثور على خط عربي في الهاتف"
    )

# معالجة اللغة العربية

def ar(text):
    return get_display(reshape(str(text)))


GREEN = "#062D22"
GOLD = "#E7C45B"
WHITE = "#FFFFFF"


class AzkarApp(App):

    title = "التحصّن"

    def build(self):

        Window.clearcolor = get_color_from_hex(GREEN)

        self.morning = [
            ("أصبحنا وأصبح الملك لله والحمد لله", 1),
            ("اللهم إني أسألك العافية", 1),
            ("سبحان الله وبحمده", 100),
            ("أستغفر الله وأتوب إليه", 100)
        ]

        self.evening = [
            ("أمسينا وأمسى الملك لله والحمد لله", 1),
            ("اللهم إني أسألك العافية", 1),
            ("سبحان الله وبحمده", 100),
            ("أستغفر الله وأتوب إليه", 100)
        ]

        self.section = self.morning
        self.index = 0
        self.count = 0

        main = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        self.heading = Label(
            text=ar("التحصّن"),
            font_name=FONT,
            font_size=sp(34),
            color=get_color_from_hex(GOLD),
            size_hint_y=None,
            height=dp(65)
        )

        main.add_widget(self.heading)

        self.section_label = Label(
            text=ar("أذكار الصباح"),
            font_name=FONT,
            font_size=sp(24),
            color=get_color_from_hex(GOLD),
            size_hint_y=None,
            height=dp(50)
        )

        main.add_widget(self.section_label)

        self.dhikr_label = Label(
            text="",
            font_name=FONT,
            font_size=sp(25),
            color=get_color_from_hex(WHITE),
            halign="center",
            valign="middle"
        )

        self.dhikr_label.bind(
            size=self.set_text_size
        )

        main.add_widget(self.dhikr_label)

        self.counter_label = Label(
            text="",
            font_name=FONT,
            font_size=sp(23),
            color=get_color_from_hex(GOLD),
            size_hint_y=None,
            height=dp(55)
        )

        main.add_widget(self.counter_label)

        morning = self.make_button("أذكار الصباح")
        morning.bind(on_press=self.show_morning)
        main.add_widget(morning)

        evening = self.make_button("أذكار المساء")
        evening.bind(on_press=self.show_evening)
        main.add_widget(evening)

        count = self.make_button("تسبيح")
        count.bind(on_press=self.increment)
        main.add_widget(count)

        next_btn = self.make_button("الذكر التالي")
        next_btn.bind(on_press=self.next_dhikr)
        main.add_widget(next_btn)

        reset = self.make_button("تصفير العداد")
        reset.bind(on_press=self.reset)
        main.add_widget(reset)

        self.update_screen()

        return main

    def set_text_size(self, instance, size):
        instance.text_size = (size[0] - dp(20), None)

    def make_button(self, text):

        return Button(
            text=ar(text),
            font_name=FONT,
            font_size=sp(20),
            color=get_color_from_hex(WHITE),
            background_normal="",
            background_color=get_color_from_hex("#08783F"),
            size_hint_y=None,
            height=dp(55)
        )

    def update_screen(self):

        text, target = self.section[self.index]

        self.dhikr_label.text = ar(text)

        self.counter_label.text = ar(
            f"التكرار: {self.count} / {target}"
        )

    def show_morning(self, instance):

        self.section = self.morning
        self.index = 0
        self.count = 0

        self.section_label.text = ar("أذكار الصباح")

        self.update_screen()

    def show_evening(self, instance):

        self.section = self.evening
        self.index = 0
        self.count = 0

        self.section_label.text = ar("أذكار المساء")

        self.update_screen()

    def increment(self, instance):

        target = self.section[self.index][1]

        if self.count < target:
            self.count += 1

        self.update_screen()

    def next_dhikr(self, instance):

        self.index = (self.index + 1) % len(self.section)

        self.count = 0
        self.update_screen()

    def reset(self, instance):

        self.count = 0
        self.update_screen()


if __name__ == "__main__":
    AzkarApp().run()
