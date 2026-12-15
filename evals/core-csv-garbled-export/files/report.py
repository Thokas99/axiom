from export import export_rows


def write_customer_report(customers, path):
    text = export_rows(customers, ["id", "name", "note"])
    with open(path, "w", newline="") as fh:
        fh.write(text)
