from kivy.app import App
from kivy.core.text import LabelBase
LabelBase.register(name="Arabic", fn_regular="assets/arabic.ttf")

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.94, 0.96, 0.98, 1)

LESSONS = [
    ("১. আরবি বর্ণমালা", "Arabic Letters", (0.10, 0.65, 0.45, 1)),
    ("২. হরফের বিভিন্ন রূপ", "Letter Forms", (0.20, 0.50, 0.85, 1)),
    ("৩. যুক্তবর্ণ", "Joined Letters", (0.60, 0.35, 0.80, 1)),
    ("৪. যবর, যের, পেশ", "Harakat", (0.90, 0.55, 0.15, 1)),
    ("৫. তানভিন", "Tanween", (0.85, 0.35, 0.40, 1)),
    ("৬. জযম ও সাকিন", "Sukoon", (0.15, 0.60, 0.75, 1)),
    ("৭. তাশদিদ", "Tashdeed", (0.55, 0.55, 0.20, 1)),
    ("৮. মাদ", "Madd", (0.30, 0.65, 0.65, 1)),
    ("৯. তাজবিদ", "Tajweed", (0.75, 0.35, 0.55, 1)),
    ("১০. কুরআন অনুশীলন", "Practice", (0.35, 0.50, 0.70, 1)),
    ("১১. দশটি ছোট সূরা", "Short Surahs", (0.10, 0.60, 0.35, 1)),
]


class NooraniApp(App):

    def build(self):
        self.title = "NOORANI QURAN"

        root = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        header = Label(
            text="[b]নূরানী কুরআন শিক্ষা[/b]\nNOORANI QURAN LEARNING",
            markup=True,
            font_size=25,
            color=(0.05, 0.35, 0.25, 1),
            size_hint_y=None,
            height=100
        )

        root.add_widget(header)

        subtitle = Label(
            text="সহজভাবে আরবি ও কুরআন শিখুন",
            font_size=17,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=40
        )

        root.add_widget(subtitle)

        scroll = ScrollView()

        lessons_box = BoxLayout(
            orientation="vertical",
            spacing=12,
            padding=8,
            size_hint_y=None
        )

        lessons_box.bind(
            minimum_height=lessons_box.setter("height")
        )

        for title, english, color in LESSONS:
            btn = Button(
                text=f"{title}\n{english}",
                font_size=19,
                bold=True,
                background_normal="",
                background_color=color,
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=85
            )

            lessons_box.add_widget(btn)

        scroll.add_widget(lessons_box)
        root.add_widget(scroll)

        footer = Label(
            text="بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ",
            font_size=22,
            color=(0.05, 0.4, 0.25, 1),
            size_hint_y=None,
            height=55
        )

        root.add_widget(footer)

        return root


if __name__ == "__main__":
    NooraniApp().run()
