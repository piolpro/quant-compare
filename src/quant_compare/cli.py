import argparse
import json
import sys
from .core import compare_files, load_reports, markdown_table, merge_benchmarks


def main(argv=None):
    parser = argparse.ArgumentParser(prog="quant-compare")
    sub = parser.add_subparsers(dest="command", required=True)
    files = sub.add_parser("files")
    files.add_argument("paths", nargs="+")
    files.add_argument("--results", nargs="*", default=[])
    files.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    rows = compare_files(args.paths)
    if args.results:
        rows = merge_benchmarks(rows, load_reports(args.results))
    print(json.dumps(rows, indent=2) if args.json else markdown_table(rows))
    return 0

if __name__ == "__main__":
    sys.exit(main())
