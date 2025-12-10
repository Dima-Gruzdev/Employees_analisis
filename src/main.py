from .cli import create_parser
from .employees import read_csv_files, generate_performance_report
from tabulate import tabulate


def main():
    parser = create_parser()
    args = parser.parse_args()

    data = list(read_csv_files(args.files))

    if args.report == 'performance':
        report_data = generate_performance_report(data)
        headers = ['Position', 'Avg Performance']
        table = [[r['position'], r['avg_performance']] for r in report_data]
        print(tabulate(table, headers=headers, tablefmt='grid'))


if __name__ == '__main__':
    main()
