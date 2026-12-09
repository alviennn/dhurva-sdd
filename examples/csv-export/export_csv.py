import csv
import io


def export_rows(rows, start=None, end=None):
    """Export records with ISO calendar dates in the half-open range [start, end)."""
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(("date", "label"))
    for date, label in rows:
        if (start is None or date >= start) and (end is None or date < end):
            writer.writerow((date, label))
    return output.getvalue()
