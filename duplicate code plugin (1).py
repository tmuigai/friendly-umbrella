from analyzer.plugins import AnalyzerPlugin
from collections import defaultdict
import hashlib

class DuplicateCodePlugin(AnalyzerPlugin):
    def analyze(self, content, file_info):
        lines = [line.strip() for line in content if line.strip() and not line.strip().startswith('#')]
        line_hashes = defaultdict(list)
        for i, line in enumerate(lines, 1):
            if len(line) > 20:  # Ignore short lines
                line_hash = hashlib.md5(line.encode()).hexdigest()
                line_hashes[line_hash].append(i)
        
        for line_hash, indices in line_hashes.items():
            if len(indices) > 1:
                file_info.setdefault('warnings', []).append(
                    f"Duplicate code in {file_info['name']} at lines {', '.join(map(str, indices))}"
                )