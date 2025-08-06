import re

def analyze_java_file(content, file_info):
    import_pattern = re.compile(r'^\s*import\s+[\w.]+;')
    method_pattern = re.compile(r'^\s*(public|private|protected)\s+\w+\s+\w+\s*\(')
    class_pattern = re.compile(r'^\s*(public\s+)?class\s+\w+')
    
    file_info['functions'] = sum(1 for line in content if method_pattern.match(line))
    file_info['classes'] = sum(1 for line in content if class_pattern.match(line))
    file_info['complexity'] = sum(1 for line in content if line.strip().startswith(('if ', 'for ', 'while ')))
    file_info['max_nesting_depth'] = calculate_nesting_depth(content)
    
    for line in content:
        if match := import_pattern.match(line):
            parts = match.group(0).split('.')
            if parts:
                file_info['dependencies'].append(parts[-1].strip(';'))

def calculate_nesting_depth(content):
    depth = 0
    max_depth = 0
    for line in content:
        if any(line.strip().startswith(s) for s in ('if ', 'for ', 'while ', '{')):
            depth += 1
            max_depth = max(max_depth, depth)
        elif line.strip().startswith('}'):
            depth -= 1
    return max_depth