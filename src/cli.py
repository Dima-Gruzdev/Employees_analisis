import argparse


def create_parser():
    parser = argparse.ArgumentParser(description="Generate reports from employee CSV files.")
    parser.add_argument('--files', nargs='+', required=True, help='Paths to CSV files.')
    parser.add_argument('--report', required=True, choices=['performance'], help='Name of report to generate.')
    return parser
