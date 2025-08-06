from analyzer.plugins import AnalyzerPlugin

class TodoCommentPlugin(AnalyzerPlugin):
    def analyze(self, content, file_info):
        for i, line in enumerate(content, 1):
            if '# TODO' in line or '# FIXME' in line:
                file_info.setdefault('warnings', []).append(
                    f"TODO/FIXME found in {file_info['name']} at line {i}"
                )