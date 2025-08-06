from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.filechooser import FileChooserListView

class FileChooserPopup(Popup):
    def __init__(self, callback, **kwargs):
        super().__init__(**kwargs)
        self.callback = callback
        self.title = "Select Files"
        self.size_hint = (0.9, 0.9)
        
        layout = BoxLayout(orientation='vertical')
        
        self.file_chooser = FileChooserListView(
            filters=['*.py', '*.js', '*.java'],
            multiselect=True
        )
        
        btn_layout = BoxLayout(size_hint_y=0.1)
        btn_select = Button(text='Select')
        btn_cancel = Button(text='Cancel')
        
        btn_select.bind(on_press=self._on_select)
        btn_cancel.bind(on_press=self.dismiss)
        
        btn_layout.add_widget(btn_select)
        btn_layout.add_widget(btn_cancel)
        
        layout.add_widget(self.file_chooser)
        layout.add_widget(btn_layout)
        
        self.content = layout
    
    def _on_select(self, instance):
        if self.file_chooser.selection:
            self.callback(self.file_chooser.selection)
        self.dismiss()