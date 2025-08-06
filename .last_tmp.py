from kivy.app import App
from kivy.core.window import Window
from ui.main_screen import MainScreen
import json

class CodeAnalyzerApp(App):
    def build(self):
        Window.size = (1200, 800)
        with open('assets/theme.json') as f:
            self.theme = json.load(f)
        Window.clearcolor = self.theme['background_dark' if self.theme['dark_mode'] else 'background']
        return MainScreen()

    def toggle_theme(self):
        self.theme['dark_mode'] = not self.theme['dark_mode']
        Window.clearcolor = self.theme['background_dark' if self.theme['dark_mode'] else 'background']
        with open('assets/theme.json', 'w') as f:
            json.dump(self.theme, f, indent=2)

if __name__ == '__main__':
    CodeAnalyzerApp().run()