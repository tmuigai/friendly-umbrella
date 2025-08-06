from collections import defaultdict

def build_dependency_graph(files, name_to_path):
    graph = defaultdict(list)
    for file in files:
        for dep in set(file['dependencies']):
            if dep in name_to_path and name_to_path[dep] != file['path']:
                graph[file['path']].append(name_to_path[dep])
    return graph

def detect_circular_dependencies(graph):
    def dfs(node, visited, stack, path):
        visited.add(node)
        stack.add(node)
        path.append(node)
        warnings = []
        for neighbor in graph[node]:
            if neighbor not in visited:
                warnings.extend(dfs(neighbor, visited, stack, path))
            elif neighbor in stack:
                cycle = path[path.index(neighbor):]
                warnings.append(f"Circular dependency detected: {' -> '.join(cycle)}")
        stack.remove(node)
        path.pop()
        return warnings

    visited = set()
    stack = set()
    warnings = []
    for node in graph:
        if node not in visited:
            warnings.extend(dfs(node, visited, stack, []))
    return warnings