import os
import json
import time
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class UserProfile:
    def __init__(self, user_id):
        self.user_id = user_id
        self.session_dir = f"profiles/sessions/{user_id}"
        os.makedirs(self.session_dir, exist_ok=True)
    
    def save_session(self, project):
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        session_path = f"{self.session_dir}/session_{timestamp}.json"
        with open(session_path, 'w') as f:
            json.dump(project, f, indent=2)
    
    def load_sessions(self):
        sessions = []
        for filename in os.listdir(self.session_dir):
            if filename.endswith('.json'):
                with open(f"{self.session_dir}/{filename}") as f:
                    sessions.append(json.load(f))
        return sorted(sessions, key=lambda x: x.get('timestamp', ''))
    
    def compare_sessions(self):
        sessions = self.load_sessions()
        if len(sessions) < 2:
            return None
        latest = sessions[-1]
        previous = sessions[-2]
        return {
            'loc_diff': latest['metrics']['total_loc'] - previous['metrics']['total_loc'],
            'complexity_diff': latest['metrics']['total_complexity'] - previous['metrics']['total_complexity'],
            'file_diff': len(latest['files']) - len(previous['files'])
        }
    
    def show_comparison(self):
        comparison = self.compare_sessions()
        if not comparison:
            return
        popup = Popup(title="Session Comparison", size_hint=(0.5, 0.5))
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(Label(text=f"LOC Difference: {comparison['loc_diff']}"))
        layout.add_widget(Label(text=f"Complexity Difference: {comparison['complexity_diff']}"))
        layout.add_widget(Label(text=f"File Count Difference: {comparison['file_diff']}"))
        layout.add_widget(Button(text="Close", on_press=popup.dismiss))
        popup.content = layout
        popup.open()