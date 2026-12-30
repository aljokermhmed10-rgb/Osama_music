# -*- coding: utf-8 -*-
"""
OSAMA MUSIC - واجهة أولية لتطبيق موسيقى باستخدام KivyMD
متوافق مبدئياً مع KivyMD 1.1.1
ضع ملف arabic.ttf بجانب main.py.
"""

import os

from kivy.lang import Builder
from kivy.clock import Clock
from kivy.core.text import LabelBase
from kivy.properties import StringProperty, ListProperty, BooleanProperty
from kivy.uix.textinput import TextInput

from kivymd.app import MDApp

import arabic_reshaper
from bidi.algorithm import get_display


# ---------------------------------------------------------
# الخط العربي
# ---------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE_DIR, "arabic.ttf")

if os.path.isfile(FONT_PATH):
    LabelBase.register(name="Arabic", fn_regular=FONT_PATH)
    ARABIC_FONT = "Arabic"
else:
    # سيعمل التطبيق بخط النظام، لكن قد لا يظهر تشكيل العربية بشكل مثالي.
    ARABIC_FONT = "Roboto"


# ---------------------------------------------------------
# معالجة اتجاه وشكل النص العربي
# ---------------------------------------------------------
def ar(text):
    """تهيئة النص العربي للعرض من اليمين إلى اليسار."""
    text = str(text)
    try:
        return get_display(arabic_reshaper.reshape(text))
    except Exception:
        return text


class ArabicInput(TextInput):
    """مربع إدخال يحاول تشكيل النص العربي أثناء عرضه."""

    def _create_line_label(self, text, hint=False):
        if any("\u0600" <= char <= "\u06ff" for char in text):
            text = ar(text)
        return super()._create_line_label(text, hint)


# ---------------------------------------------------------
# واجهة التطبيق
# ---------------------------------------------------------
KV = """
MDScreen:
    md_bg_color: app.bg_color

    MDBoxLayout:
        orientation: "vertical"
        padding: "18dp"
        spacing: "12dp"

        # الشريط العلوي
        MDBoxLayout:
            size_hint_y: None
            height: "55dp"
            spacing: "5dp"

            Label:
                text: "OSAMA MUSIC"
                font_size: "23sp"
                bold: True
                color: app.gold
                halign: "left"
                valign: "middle"
                text_size: self.size

            MDIconButton:
                icon: "theme-light-dark"
                theme_icon_color: "Custom"
                icon_color: app.gold
                on_release: app.toggle_theme()

            MDIconButton:
                icon: "translate"
                theme_icon_color: "Custom"
                icon_color: app.gold
                on_release: app.toggle_language()

        # الترحيب
        Label:
            text: app.welcome
            font_name: app.arabic_font
            font_size: "22sp"
            size_hint_y: None
            height: "55dp"
            color: app.gold
            halign: "center"
            valign: "middle"
            text_size: self.size

        # مربع البحث
        ArabicInput:
            id: search
            hint_text: app.search_text
            font_name: app.arabic_font
            font_size: "18sp"
            multiline: False
            size_hint_y: None
            height: "55dp"
            padding: ["15dp", "15dp"]
            foreground_color: app.text_color
            hint_text_color: app.gold
            background_normal: ""
            background_active: ""
            background_color: app.card_color
            cursor_color: app.gold
            write_tab: False
            halign: "right"

        # عنوان المكتبة
        Label:
            text: app.library_text
            font_name: app.arabic_font
            font_size: "24sp"
            bold: True
            size_hint_y: None
            height: "55dp"
            color: app.text_color
            halign: "center"
            valign: "middle"
            text_size: self.size

        # مساحة قائمة الأغاني
        MDBoxLayout:
            size_hint_y: 1
            spacing: "10dp"

            MDIcon:
                icon: "music"
                theme_icon_color: "Custom"
                icon_color: app.gold
                size_hint_x: None
                width: "35dp"

            Label:
                text: app.empty_text
                font_name: app.arabic_font
                font_size: "18sp"
                color: app.text_color
                halign: "center"
                valign: "middle"
                text_size: self.size

        # المشغل السفلي
        MDCard:
            orientation: "vertical"
            padding: "12dp"
            spacing: "5dp"
            size_hint_y: None
            height: "145dp"
            md_bg_color: app.player_color
            radius: [20, 20, 20, 20]
            elevation: 3

            Label:
                text: app.player_text
                font_name: app.arabic_font
                font_size: "20sp"
                color: app.text_color
                halign: "center"
                valign: "middle"
                text_size: self.size

            MDBoxLayout:
                size_hint_y: None
                height: "65dp"
                spacing: "15dp"

                Widget:

                MDIconButton:
                    icon: "skip-previous"
                    theme_icon_color: "Custom"
                    icon_color: app.gold
                    on_release: app.previous_music()

                MDIconButton:
                    id: play_button
                    icon: app.play_icon
                    theme_icon_color: "Custom"
                    icon_color: app.gold
                    on_release: app.play_music()

                MDIconButton:
                    icon: "skip-next"
                    theme_icon_color: "Custom"
                    icon_color: app.gold
                    on_release: app.next_music()

                Widget:
"""


class OsamaMusic(MDApp):
    dark = BooleanProperty(True)
    english = BooleanProperty(False)
    playing = BooleanProperty(False)

    gold = ListProperty([0.95, 0.68, 0.20, 1])
    bg_color = ListProperty([0.005, 0.005, 0.005, 1])
    card_color = ListProperty([0.10, 0.11, 0.14, 1])
    player_color = ListProperty([0.10, 0.02, 0.02, 1])
    text_color = ListProperty([1, 1, 1, 1])

    arabic_font = StringProperty(ARABIC_FONT)

    player_colors = [
        [0.10, 0.11, 0.14, 1],
        [0.12, 0.02, 0.18, 1],
        [0.02, 0.08, 0.22, 1],
        [0.20, 0.02, 0.05, 1],
        [0.02, 0.16, 0.12, 1],
        [0.20, 0.10, 0.01, 1],
        [0.15, 0.02, 0.10, 1],
        [0.02, 0.13, 0.18, 1],
        [0.16, 0.13, 0.02, 1],
        [0.18, 0.03, 0.02, 1],
    ]

    color_index = 0

    welcome = StringProperty("")
    search_text = StringProperty("")
    library_text = StringProperty("")
    empty_text = StringProperty("")
    player_text = StringProperty("")
    play_icon = StringProperty("play-circle")

    def on_start(self):
        self.update_text()
        Clock.schedule_interval(self.change_player_color, 4)

    def on_stop(self):
        Clock.unschedule(self.change_player_color)

    def change_player_color(self, _dt):
        self.player_color = self.player_colors[self.color_index]
        self.color_index = (self.color_index + 1) % len(self.player_colors)

    def update_text(self):
        if self.english:
            self.welcome = "Welcome to Osama Music"
            self.search_text = "Search songs..."
            self.library_text = "Your Library"
            self.empty_text = "Your songs will appear here"
            self.player_text = "Now Playing"
        else:
            self.welcome = ar("مرحباً بك يا أسامة")
            self.search_text = ar("ابحث عن أغنية...")
            self.library_text = ar("مكتبتي الموسيقية")
            self.empty_text = ar("ستظهر أغانيك هنا")
            self.player_text = ar("المشغل الآن")

    def toggle_language(self):
        self.english = not self.english
        self.update_text()

    def toggle_theme(self):
        self.dark = not self.dark

        if self.dark:
            self.bg_color = [0.005, 0.005, 0.005, 1]
            self.card_color = [0.10, 0.11, 0.14, 1]
            self.text_color = [1, 1, 1, 1]
        else:
            self.bg_color = [0.96, 0.96, 0.94, 1]
            self.card_color = [1, 1, 1, 1]
            self.text_color = [0.08, 0.08, 0.08, 1]

    def play_music(self):
        # هذا الزر يغيّر الحالة فقط. سنضيف تشغيل ملفات الصوت في المرحلة التالية.
        self.playing = not self.playing
        self.play_icon = "pause-circle" if self.playing else "play-circle"
        print("Play" if self.playing else "Pause")

    def next_music(self):
        print("Next music")

    def previous_music(self):
        print("Previous music")

    def build(self):
        self.title = "OSAMA MUSIC"
        self.update_text()
        return Builder.load_string(KV)


if __name__ == "__main__":
    OsamaMusic().run()
