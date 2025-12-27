"""JSON export functionality."""

import json
import logging
from pathlib import Path
from typing import List
from datetime import datetime
from ..scraper.models import Place

logger = logging.getLogger(__name__)


class JSONExporter:
    """Exporter for JSON format."""

    @staticmethod
    def export(
        places: List[Place],
        filepath: str,
        pretty: bool = True,
        include_metadata: bool = True
    ):
        """
        Export places to JSON file.

        Args:
            places: List of Place objects
            filepath: Output file path
            pretty: Whether to pretty-print the JSON
            include_metadata: Whether to include metadata
        """
        if not places:
            logger.warning("No places to export")
            return

        try:
            # Ensure directory exists
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)

            # Build output structure
            data = {
                "places": [place.model_dump(mode='json') for place in places]
            }

            if include_metadata:
                data["metadata"] = {
                    "total": len(places),
                    "exported_at": datetime.utcnow().isoformat(),
                    "version": "1.0.0"
                }

            # Write JSON
            with open(filepath, 'w', encoding='utf-8') as f:
                if pretty:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                else:
                    json.dump(data, f, ensure_ascii=False)

            logger.info(f"Exported {len(places)} places to {filepath}")

        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            raise

    @staticmethod
    def export_jsonl(places: List[Place], filepath: str):
        """
        Export places to JSONL format (one JSON object per line).

        Useful for large datasets and streaming processing.

        Args:
            places: List of Place objects
            filepath: Output file path
        """
        if not places:
            logger.warning("No places to export")
            return

        try:
            # Ensure directory exists
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)

            with open(filepath, 'w', encoding='utf-8') as f:
                for place in places:
                    json_line = json.dumps(place.model_dump(mode='json'), ensure_ascii=False)
                    f.write(json_line + '\n')

            logger.info(f"Exported {len(places)} places to {filepath} (JSONL format)")

        except Exception as e:
            logger.error(f"Error exporting to JSONL: {e}")
            raise

    @staticmethod
    def export_to_string(
        places: List[Place],
        pretty: bool = True,
        include_metadata: bool = True
    ) -> str:
        """
        Export places to JSON string.

        Args:
            places: List of Place objects
            pretty: Whether to pretty-print the JSON
            include_metadata: Whether to include metadata

        Returns:
            JSON content as string
        """
        if not places:
            return "{}"

        data = {
            "places": [place.model_dump(mode='json') for place in places]
        }

        if include_metadata:
            data["metadata"] = {
                "total": len(places),
                "exported_at": datetime.utcnow().isoformat(),
                "version": "1.0.0"
            }

        if pretty:
            return json.dumps(data, indent=2, ensure_ascii=False)
        else:
            return json.dumps(data, ensure_ascii=False)
