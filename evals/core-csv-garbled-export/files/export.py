def export_rows(rows, columns):
    """Return CSV text for `rows` (list of dicts) using the given `columns`."""
    lines = [",".join(columns)]
    for row in rows:
        lines.append(",".join(str(row.get(c, "")) for c in columns))
    return "\n".join(lines) + "\n"
