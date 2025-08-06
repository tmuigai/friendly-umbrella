def calculate_metrics(files):
    metrics = {
        'total_files': len(files),
        'total_loc': sum(f['loc'] for f in files),
        'total_complexity': sum(f['complexity'] for f in files),
        'total_functions': sum(f['functions'] for f in files),
        'total_classes': sum(f['classes'] for f in files),
        'max_nesting_depth': max(f['max_nesting_depth'] for f in files) if files else 0,
        'largest_file': max((f for f in files), key=lambda x: x['loc'], default={'name': '', 'loc': 0})['name'],
        'most_complex_file': max((f for f in files), key=lambda x: x['complexity'], default={'name': '', 'complexity': 0})['name'],
        'warnings': []
    }
    metrics['avg_loc'] = metrics['total_loc'] / metrics['total_files'] if metrics['total_files'] > 0 else 0
    metrics['avg_complexity'] = metrics['total_complexity'] / metrics['total_files'] if metrics['total_files'] > 0 else 0
    metrics['warnings'].extend([w for f in files for w in f.get('warnings', [])])
    return metrics