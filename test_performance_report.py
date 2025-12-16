from performance_report import build_performance_report


def test_performance_report():
    rows = [
        {"position": "Backend", "performance": "4.0"},
        {"position": "Backend", "performance": "5.0"},
        {"position": "QA", "performance": "4.5"},
    ]

    result = build_performance_report(rows)

    assert result[0][0] == "Backend"
    assert result[0][1] == 4.5
