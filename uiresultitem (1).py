from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty

class AnalysisResultItem(BoxLayout):
    key = StringProperty("")
    value = StringProperty("")