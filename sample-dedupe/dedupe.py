import duckdb


class CSVDedupe:
    def __init__(self, source_csv, comparison_csv, deduped_csv ):
        self.source_csv = source_csv
        self.comparison_csv = comparison_csv
        self.deduped_csv = deduped_csv

    def deduplicate(self):
        query = f"""
            COPY (
                SELECT source.*
                FROM read_csv_auto('{self.source_csv}') AS source
                ANTI JOIN read_csv_auto('{self.comparison_csv}') AS comparison
                ON source.Cell = comparison.Cell
                OR source.Landline = comparison.Landline
                OR source.Cell = comparison.Landline
                OR source.Landline = comparison.Cell
            )
            TO '{self.deduped_csv}'
            (HEADER, DELIMITER ',');
    """

        with duckdb.connect() as con:
            con.execute(query)

deduplicator = CSVDedupe(
    "TTW_scrubbed.csv",
    "CATI_scrubbed.csv",
    "CATI_deduped.csv")

deduplicator.deduplicate()