from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.progressbar import ProgressBar
from kivy.uix.label import Label

class ProgressPopup(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "Analyzing..."
        self.size_hint = (0.5, 0.3)
        layout = BoxLayout(orientation='vertical')
        self.progress_bar = ProgressBar(max=100)
        layout.add_widget(Label(text="Processing files..."))
        layout.add_widget(self.progress_bar)
        self.content = layout
    
    def update_progress(self, value):
        self.progress_bar.value = value