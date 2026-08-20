import time

import duckdb
import logging
import time
from pathvalidate import sanitize_filename


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CSVDedupe:
    def __init__(self, source_csv, comparison_csv, deduped_csv ):
        self.source_csv = sanitize_filename(source_csv)
        self.comparison_csv = sanitize_filename(comparison_csv)
        self.deduped_csv = sanitize_filename(deduped_csv)

        self.source_count = 0
        self.deduped_count = 0
        self.removed_count = 0
        self.execution_time = 0

    def deduplicate(self):
        start_time = time.perf_counter()

        logger.info("Starting deduplication ...")
        logger.info(f"Source CSV: {self.source_csv}")
        logger.info(f"Comparison CSV: {self.comparison_csv}")
        logger.info(f"Deduped CSV: {self.deduped_csv}")

        dedupe_query = f"""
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
        try:
            with duckdb.connect() as con:

                # Count source records
                self.source_count = con.execute(f"""
                    SELECT COUNT(*) 
                    FROM read_csv_auto('{self.source_csv}')
                    """).fetchone()[0]


                # Perform Deduplication
                con.execute(dedupe_query)

                # Count deduped records
                self.deduped_count = con.execute(f"""
                    SELECT COUNT(*) 
                    FROM read_csv_auto('{self.deduped_csv}')
                    """).fetchone()[0]

                self.removed_count = self.source_count - self.deduped_count
                self.execution_time = time.perf_counter() - start_time

                self._log_summary()

        except Exception:
            logger.exception("Deduplication failed")
            raise

    def _log_summary(self):
        logger.info("=" * 50)
        logger.info("DEDUPE SUMMARY")
        logger.info("=" * 50)

        logger.info(
            "Source records:  %d",
            self.source_count
        )
        logger.info(
            "Records removed: %d",
            self.removed_count
        )
        logger.info(
            "Records retained: %d",
            self.deduped_count
        )
        logger.info(
            "Execution time:   %.2f seconds",
            self.execution_time
        )
        logger.info(
            "Output: %s",
            self.deduped_csv
        )
        logger.info("=" * 50)


if __name__ == "__main__":

    csv_dedupe = CSVDedupe(
    source_csv = "CATI_scrubbed.csv",
    comparison_csv = "TTW_scrubbed.csv",
    deduped_csv = "CATI_deduped.csv")

    csv_dedupe.deduplicate()