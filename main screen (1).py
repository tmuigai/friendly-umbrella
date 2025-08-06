from kivy.uix.boxlayout import BoxLayout
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.properties import ObjectProperty, ListProperty
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from .file_item import FileItem
from .result_item import AnalysisResultItem
from .dependency_graph import DependencyGraphItem
from .warnings_view import WarningItem
from .progress_popup import ProgressPopup
from analyzer.engine import CodeAnalyzer
from file_chooser_popup import FileChooserPopup
from reports.exports import export_to_json, export_to_csv, export_to_html
from profiles.user import UserProfile
import os
import networkx as nx
import matplotlib.pyplot as plt
import io
from kivy.core.image import Image as CoreImage
from kivy.app import App

class MainScreen(BoxLayout):
    file_list = ObjectProperty(None)
    metrics_list = ObjectProperty(None)
    graph_list = ObjectProperty(None)
    warnings_list = ObjectProperty(None)
    ai_insights_list = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.analyzer = CodeAnalyzer()
        self.files = []
        self.recursive_mode = False
        self.user_profile = UserProfile("default_user")
        self.bind(size=self._update_background, pos=self._update_background)
    
    def _update_background(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*App.get_running_app().theme['background_dark' if App.get_running_app().theme['dark_mode'] else 'background'])
            Rectangle(pos=self.pos, size=self.size)
    
    def open_file_chooser(self):
        popup = FileChooserPopup(self.add_files)
        popup.open()
    
    def toggle_recursive(self, instance):
        self.recursive_mode = instance.state == 'down'
    
    def toggle_theme(self):
        App.get_running_app().toggle_theme()
        self._update_background()
    
    def add_files(self, selected_files):
        self.files.extend(selected_files)
        self.update_file_list()
        self.analyze_files()
    
    def update_file_list(self):
        self.file_list.clear_widgets()
        for file_path in self.files:
            file_item = FileItem(
                file_path=file_path,
                file_size=os.path.getsize(file_path),
                callback=self.remove_file
            )
            self.file_list.add_widget(file_item)
    
    def remove_file(self, file_path):
        if file_path in self.files:
            self.files.remove(file_path)
            self.update_file_list()
            self.analyze_files()
    
    def analyze_files(self):
        if not self.files:
            self.metrics_list.clear_widgets()
            self.graph_list.clear_widgets()
            self.warnings_list.clear_widgets()
            self.ai_insights_list.clear_widgets()
            return
        
        popup = ProgressPopup()
        popup.open()
        
        def analyze(dt):
            project = self.analyzer.analyze(self.files, recursive=self.recursive_mode, user_id=self.user_profile.user_id)
            popup.update_progress(50)
            
            # Update Metrics Tab
            self.metrics_list.clear_widgets()
            for key, value in project['metrics'].items():
                if key != 'warnings':
                    result_item = AnalysisResultItem(key=key, value=str(value))
                    self.metrics_list.add_widget(result_item)
            
            # Update Graph Tab
            self.graph_list.clear_widgets()
            G = nx.DiGraph()
            for source, deps in project['graph'].items():
                G.add_node(source)
                for dep in deps:
                    G.add_edge(source, dep)
            plt.figure(figsize=(8, 6))
            nx.draw(G, with_labels=True, node_color='lightblue', font_size=8)
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            plt.close()
            img = Image(source='', texture=CoreImage(buf, ext='png').texture)
            self.graph_list.add_widget(img)
            
            # Update Warnings Tab
            self.warnings_list.clear_widgets()
            for warning in project['metrics']['warnings']:
                warning_item = WarningItem(warning_text=warning)
                self.warnings_list.add_widget(warning_item)
            
            # Update AI Insights Tab
            self.ai_insights_list.clear_widgets()
            for insight in project['ai_insights']:
                layout = BoxLayout(size_hint_y=None, height=60)
                layout.add_widget(Label(text=f"{insight['file']}: {insight['query']}"))
                layout.add_widget(Label(text=insight['response']))
                self.ai_insights_list.add_widget(layout)
            
            # Generate Charts
            self._generate_charts(project)
            
            # Save session
            self.user_profile.save_session(project)
            popup.update_progress(100)
            popup.dismiss()
        
        Clock.schedule_once(analyze, 0.1)
    
    def _generate_charts(self, project):
        os.makedirs('assets/charts', exist_ok=True)
        
        # LOC Bar Chart
        plt.figure(figsize=(8, 4))
        files = [f['name'] for f in project['files']]
        locs = [f['loc'] for f in project['files']]
        plt.bar(files, locs)
        plt.xlabel('Files')
        plt.ylabel('Lines of Code')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig('assets/charts/loc_chart.png')
        plt.close()
        
        # Complexity Bar Chart
        plt.figure(figsize=(8, 4))
        complexities = [f['complexity'] for f in project['files']]
        plt.bar(files, complexities)
        plt.xlabel('Files')
        plt.ylabel('Complexity')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig('assets/charts/complexity_chart.png')
        plt.close()
        
        # Import Type Pie Chart
        internal = sum(len(f['dependencies']) for f in project['files'])
        external = sum(1 for f in project['files'] for d in f['dependencies'] if d not in [os.path.splitext(os.path.basename(p))[0] for p in self.files])
        plt.figure(figsize=(8, 4))
        plt.pie([internal, external], labels=['Internal', 'External'], autopct='%1.1f%%')
        plt.savefig('assets/charts/import_types.png')
        plt.close()
    
    def export_json(self):
        project = self.analyzer.analyze(self.files, recursive=self.recursive_mode)
        export_to_json(project, "reports/exports/project_analysis.json")
    
    def export_csv(self):
        project = self.analyzer.analyze(self.files, recursive=self.recursive_mode)
        export_to_csv(project, "reports/exports/project_analysis.csv")
    
    def export_html(self):
        project = self.analyzer.analyze(self.files, recursive=self.recursive_mode)
        export_to_html(project, "reports/exports/project_analysis.html")