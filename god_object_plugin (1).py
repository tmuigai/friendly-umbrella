from analyzer.plugins import AnalyzerPlugin
import ast

class GodObjectPlugin(AnalyzerPlugin):
    def analyze(self, content, file_info):
        if file_info['type'] != '.py':
            return
        try:
            tree = ast.parse(''.join(content))
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    methods = sum(1 for n in ast.walk(node) if isinstance(n, ast.FunctionDef))
                    if methods > 10:
                        file_info.setdefault('warnings', []).append(
                            f"Potential God Object: Class '{node.name}' in {file_info['name']} has {methods} methods"
                        )
        except SyntaxError:
            pass