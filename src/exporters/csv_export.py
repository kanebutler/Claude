"""CSV export functionality."""

import csv
import logging
from pathlib import Path
from typing import List
from ..scraper.models import Place

logger = logging.getLogger(__name__)


class CSVExporter:
    """Exporter for CSV format."""

    @staticmethod
    def export(places: List[Place], filepath: str, encoding: str = 'utf-8-sig'):
        """
        Export places to CSV file.

        Args:
            places: List of Place objects
            filepath: Output file path
            encoding: File encoding (utf-8-sig for Excel compatibility)
        """
        if not places:
            logger.warning("No places to export")
            return

        try:
            # Ensure directory exists
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)

            # Convert places to flat dictionaries
            rows = [place.to_flat_dict() for place in places]

            # Get all unique field names
            fieldnames = set()
            for row in rows:
                fieldnames.update(row.keys())

            fieldnames = sorted(fieldnames)

            # Write CSV
            with open(filepath, 'w', newline='', encoding=encoding) as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)

            logger.info(f"Exported {len(places)} places to {filepath}")

        except Exception as e:
            logger.error(f"Error exporting to CSV: {e}")
            raise

    @staticmethod
    def export_to_string(places: List[Place]) -> str:
        """
        Export places to CSV string.

        Args:
            places: List of Place objects

        Returns:
            CSV content as string
        """
        if not places:
            return ""

        import io

        rows = [place.to_flat_dict() for place in places]
        fieldnames = set()
        for row in rows:
            fieldnames.update(row.keys())
        fieldnames = sorted(fieldnames)

        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

        return output.getvalue()
