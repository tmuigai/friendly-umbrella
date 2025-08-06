from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, ListProperty

class DependencyGraphItem(BoxLayout):
    source_file = StringProperty("")
    dependencies = ListProperty([])