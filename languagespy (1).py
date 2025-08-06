import ast
import re

def analyze_python_file(content, file_info):
    import_pattern = re.compile(
        r'^\s*(?:from\s+([\w.]+)\s+import|import\s+([\w\s,]+))'
    )
    try:
        tree = ast.parse(''.join(content))
        file_info['functions'] = sum(1 for node in ast.walk(tree) if isinstance(node, ast.FunctionDef))
        file_info['classes'] = sum(1 for node in ast.walk(tree) if isinstance(node, ast.ClassDef))
        file_info['max_nesting_depth'] = calculate_nesting_depth(tree)
        file_info['complexity'] = calculate_complexity(tree)
        file_info['function_lengths'] = calculate_function_lengths(tree)
    except SyntaxError as e:
        file_info['warnings'] = [f"Syntax error: {str(e)}"]

    for line in content:
        if match := import_pattern.match(line):
            if match.group(1):
                file_info['dependencies'].append(match.group(1).split('.')[0])
            elif match.group(2):
                for dep in re.split(r'\s*,\s*', match.group(2)):
                    file_info['dependencies'].append(dep.strip().split('.')[0])

def calculate_complexity(tree):
    complexity = 1
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.While, ast.Try, ast.With)):
            complexity += 1
        elif isinstance(node, (ast.BoolOp)):
            complexity += 1
    return complexity

def calculate_nesting_depth(tree):
    def get_depth(node, current_depth=0):
        max_depth = current_depth
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.With, ast.Try)):
                max_depth = max(max_depth, get_depth(child, current_depth + 1))
            else:
                max_depth = max(max_depth, get_depth(child, current_depth))
        return max_depth
    return get_depth(tree)

def calculate_function_lengths(tree):
    lengths = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            lengths[node.name] = node.end_lineno - node.lineno + 1
    return lengths