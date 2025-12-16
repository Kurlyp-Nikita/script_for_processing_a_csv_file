from performance_report import build_performance_report


def generate_report(report_name, rows):
    if report_name == "performance":
        return build_performance_report(rows)

    raise ValueError(f"Unknown report: {report_name}")
