import os
import importlib
from plugins import todo_plugin, unused_import_plugin, duplicate_code_plugin, god_object_plugin

class AnalyzerPlugin:
    def analyze(self, content, file_info):
        pass

class PluginManager:
    def __init__(self):
        self.plugins = []

    def register_plugins(self):
        self.plugins.extend([
            todo_plugin.TodoCommentPlugin(),
            unused_import_plugin.UnusedImportPlugin(),
            duplicate_code_plugin.DuplicateCodePlugin(),
            god_object_plugin.GodObjectPlugin()
        ])
        plugin_dir = 'plugins'
        for filename in os.listdir(plugin_dir):
            if filename.endswith('.py') and filename not in ['__init__.py', 'todo_plugin.py', 'unused_import_plugin.py', 'duplicate_code_plugin.py', 'god_object_plugin.py']:
                module_name = filename[:-3]
                module = importlib.import_module(f'plugins.{module_name}')
                for attr in dir(module):
                    obj = getattr(module, attr)
                    if isinstance(obj, type) and issubclass(obj, AnalyzerPlugin) and obj != AnalyzerPlugin:
                        self.plugins.append(obj())

    def run_plugins(self, content, file_info):
        for plugin in self.plugins:
            plugin.analyze(content, file_info)