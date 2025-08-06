from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, NumericProperty, ObjectProperty
import os
import time

class FileItem(BoxLayout):
    file_path = StringProperty("")
    file_size = NumericProperty(0)
    callback = ObjectProperty(None)
    last_modified = StringProperty("")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if self.file_path:
            self.last_modified = time.ctime(os.path.getmtime(self.file_path))
    
    def remove_file(self):
        if self.callback:
            self.callback(self.file_path)