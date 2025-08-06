import re

def analyze_javascript_file(content, file_info):
    import_pattern = re.compile(r'^\s*import.*from\s+[\'"]([\w./]+)[\'"]')
    function_pattern = re.compile(r'^\s*(function\s+\w+\s*\(|const\s+\w+\s*=\s*\([^)]*\)\s*=>)')
    class_pattern = re.compile(r'^\s*class\s+\w+')
    
    file_info['functions'] = sum(1 for line in content if function_pattern.match(line))
    file_info['classes'] = sum(1 for line in content if class_pattern.match(line))
    file_info['complexity'] = sum(1 for line in content if line.strip().startswith(('if ', 'for ', 'while ')))
    file_info['max_nesting_depth'] = calculate_nesting_depth(content)
    
    for line in content:
        if match := import_pattern.match(line):
            file_info['dependencies'].append(match.group(1).split('/')[0])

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