import os
import re
import ast
import requests
from collections import defaultdict
from .metrics import calculate_metrics
from .dependencies import build_dependency_graph, detect_circular_dependencies
from .plugins import PluginManager
from .languages.python import analyze_python_file
from .languages.javascript import analyze_javascript_file
from .languages.java import analyze_java_file

class CodeAnalyzer:
    def __init__(self):
        self.supported_extensions = {
            '.py': analyze_python_file,
            '.js': analyze_javascript_file,
            '.java': analyze_java_file
        }
        self.plugin_manager = PluginManager()
        self.plugin_manager.register_plugins()

    def analyze(self, file_paths, recursive=False, user_id=None):
        project = {
            'files': [],
            'graph': defaultdict(list),
            'metrics': {
                'total_files': 0,
                'total_loc': 0,
                'avg_loc': 0,
                'total_complexity': 0,
                'total_functions': 0,
                'total_classes': 0,
                'max_nesting_depth': 0,
                'warnings': []
            },
            'user_id': user_id
        }

        if recursive:
            file_paths = self._get_recursive_files(file_paths)

        name_to_path = {}
        for path in file_paths:
            ext = os.path.splitext(path)[1].lower()
            if ext in self.supported_extensions:
                file_info = self._create_file_info(path, ext)
                project['files'].append(file_info)
                name = os.path.splitext(os.path.basename(path))[0]
                name_to_path[name] = path

        project['metrics'] = calculate_metrics(project['files'])
        project['graph'] = build_dependency_graph(project['files'], name_to_path)
        project['metrics']['warnings'].extend(detect_circular_dependencies(project['graph']))
        project['ai_insights'] = self.ai_analyze(project)

        return project

    def _get_recursive_files(self, paths):
        all_files = []
        for path in paths:
            if os.path.isdir(path):
                for root, _, files in os.walk(path):
                    for file in files:
                        if file.endswith(tuple(self.supported_extensions.keys())):
                            all_files.append(os.path.join(root, file))
            elif os.path.splitext(path)[1].lower() in self.supported_extensions:
                all_files.append(path)
        return all_files

    def _create_file_info(self, path, ext):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.readlines()
        except Exception as e:
            print(f"Error reading {path}: {str(e)}")
            content = []

        file_info = {
            'path': path,
            'name': os.path.basename(path),
            'type': ext,
            'dependencies': [],
            'loc': len(content),
            'complexity': 0,
            'functions': 0,
            'classes': 0,
            'max_nesting_depth': 0,
            'warnings': [],
            'metadata': {
                'size': os.path.getsize(path),
                'last_modified': os.path.getmtime(path)
            }
        }

        self.supported_extensions[ext](content, file_info)
        self.plugin_manager.run_plugins(content, file_info)
        return file_info

    def ai_analyze(self, project):
        # Simulated AI analysis (replace with xAI API call: https://x.ai/api)
        insights = []
        for file_info in project['files']:
            with open(file_info['path'], 'r', encoding='utf-8') as f:
                code = f.read()
            if file_info['complexity'] > 10:
                insights.append({
                    'file': file_info['name'],
                    'query': 'Is this too complex?',
                    'response': f"Complexity {file_info['complexity']} exceeds threshold. Consider refactoring.",
                    'suggestions': ['Split large functions', 'Reduce nesting']
                })
            if file_info['loc'] > 1000:
                insights.append({
                    'file': file_info['name'],
                    'query': 'Is this file too large?',
                    'response': f"File has {file_info['loc']} lines. Consider modularizing.",
                    'suggestions': ['Extract modules', 'Split into smaller files']
                })
        return insights