import argparse
from analyzer.engine import CodeAnalyzer
from reports.exports import export_to_json, export_to_csv, export_to_html

def main():
    parser = argparse.ArgumentParser(description="Code Analyzer CLI")
    parser.add_argument('paths', nargs='+', help="Files or directories to analyze")
    parser.add_argument('--recursive', action='store_true', help="Recursively analyze directories")
    parser.add_argument('--output', default='analysis', help="Output file prefix")
    parser.add_argument('--format', choices=['json', 'csv', 'html'], default='json', help="Output format")
    parser.add_argument('--user', default='default_user', help="User ID for session tracking")
    args = parser.parse_args()
    
    analyzer = CodeAnalyzer()
    project = analyzer.analyze(args.paths, recursive=args.recursive, user_id=args.user)
    
    if args.format == 'json':
        export_to_json(project, f"{args.output}.json")
    elif args.format == 'csv':
        export_to_csv(project, f"{args.output}.csv")
    elif args.format == 'html':
        export_to_html(project, f"{args.output}.html")
    
    print(f"Analysis saved to {args.output}.{args.format}")

if __name__ == '__main__':
    main()