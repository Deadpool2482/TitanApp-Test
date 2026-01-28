import os
import sys
# os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.config import Config
try:
    Config.set('graphics', 'width', '500')
    Config.set('graphics', 'height', '1084')
    Config.set('graphics', 'resizable', '0')
except: pass

from kivy.core.window import Window
from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.button import MDFillRoundFlatButton, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.list import TwoLineAvatarIconListItem, ImageLeftWidget
from kivymd.uix.screen import MDScreen
from kivy.properties import StringProperty, NumericProperty
from kivy.clock import Clock
from kivy.network.urlrequest import UrlRequest
from kivy.utils import platform

APP_TITLE = "My Titan App"
API_KEY = ""
PRIMARY_COLOR = "Blue"

CITY_TARGET = "Milan,IT"
UNIT_SYS = "metric"

KV = '''
MDScreen:
    md_bg_color: 0.1, 0.1, 0.1, 1
    MDBoxLayout:
        orientation: 'vertical'
        padding: "20dp"
        MDLabel:
            text: app.city_name
            font_style: "H4"
            theme_text_color: "Custom"
            text_color: 1,1,1,1
            halign: "center"
        MDLabel:
            text: app.temp_now
            font_style: "H1"
            halign: "center"
            theme_text_color: "Custom"
            text_color: 1,1,1,1
        MDFillRoundFlatButton:
            text: "Aggiorna"
            pos_hint: {"center_x": .5}
            on_release: app.get_weather()
'''
class MainApp(MDApp):
    temp_now = StringProperty("--")
    city_name = StringProperty(CITY_TARGET)

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = PRIMARY_COLOR
        Clock.schedule_once(lambda x: self.get_weather(), 1)
        return Builder.load_string(KV)

    def get_weather(self):
        url = f"https://api.openweathermap.org/data/2.5/weather?q=Milan,IT&appid={API_KEY}&units={UNIT_SYS}"
        UrlRequest(url, on_success=self.process)

    def process(self, req, res):
        self.temp_now = str(res['main']['temp']) + "°"
        self.city_name = res['name']

if __name__ == '__main__': MainApp().run()
