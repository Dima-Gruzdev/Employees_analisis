import csv
from collections import defaultdict
from typing import List, Dict, Any, Iterator


def read_csv_files(file_paths: List[str]) -> Iterator[Dict[str, Any]]:
    """Читает несколько CSV-файлов и возвращает итератор по строкам."""
    for file_path in file_paths:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                yield row


def generate_performance_report(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Формирует отчёт 'performance': список позиций и средней эффективности.
    Сортирует по убыванию эффективности.
    """
    perf_by_position = defaultdict(list)
    for row in data:
        position = row['position']
        performance = float(row['performance'])
        perf_by_position[position].append(performance)

    report = []
    for position, perfs in perf_by_position.items():
        avg_perf = sum(perfs) / len(perfs)
        report.append({
            'position': position,
            'avg_performance': round(avg_perf, 2)
        })
    report.sort(key=lambda x: x['avg_performance'], reverse=True)
    return report
