from analyzer.plugins import AnalyzerPlugin
import ast

class UnusedImportPlugin(AnalyzerPlugin):
    def analyze(self, content, file_info):
        if file_info['type'] != '.py':
            return
        try:
            tree = ast.parse(''.join(content))
            imports = set()
            used = set()
            
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for name in node.names:
                        imports.add(name.name.split('.')[0])
                elif isinstance(node, ast.ImportFrom):
                    for name in node.names:
                        imports.add(name.name)
                elif isinstance(node, ast.Name):
                    used.add(node.id)
            
            unused = imports - used
            for imp in unused:
                file_info.setdefault('warnings', []).append(
                    f"Unused import '{imp}' in {file_info['name']}"
                )
        except SyntaxError:
            pass