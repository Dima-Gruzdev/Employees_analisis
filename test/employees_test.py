from pathlib import Path

import pytest
import tempfile

from src.employees import generate_performance_report, read_csv_files


@pytest.fixture
def sample_csv_data():
    return [
        {'name': 'Alex', 'position': 'Backend Developer', 'performance': '4.8'},
        {'name': 'Maria', 'position': 'Frontend Developer', 'performance': '4.7'},
        {'name': 'John', 'position': 'Backend Developer', 'performance': '4.6'},
    ]


def test_generate_performance_report(sample_csv_data):
    report = generate_performance_report(sample_csv_data)
    assert len(report) == 2
    assert report[0]['position'] == 'Backend Developer'
    assert report[0]['avg_performance'] == 4.7
    assert report[1]['position'] == 'Frontend Developer'
    assert report[1]['avg_performance'] == 4.7


def test_read_csv_files():
    with tempfile.TemporaryDirectory() as tmpdir:
        csv_path = Path(tmpdir) / "test.csv"
        csv_path.write_text(
            'name,position,completed_tasks,performance,skills,team,experience_years\n'
            'Alex,Backend,45,4.8,"Python",API,5\n'
        )
        data = list(read_csv_files([str(csv_path)]))
        assert len(data) == 1
        assert data[0]['name'] == 'Alex'
        assert data[0]['performance'] == '4.8'
