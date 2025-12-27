"""Excel export functionality."""

import logging
from pathlib import Path
from typing import List
from datetime import datetime
from ..scraper.models import Place

logger = logging.getLogger(__name__)


class ExcelExporter:
    """Exporter for Excel (XLSX) format."""

    @staticmethod
    def export(places: List[Place], filepath: str):
        """
        Export places to Excel file.

        Args:
            places: List of Place objects
            filepath: Output file path
        """
        if not places:
            logger.warning("No places to export")
            return

        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, Alignment, PatternFill
            from openpyxl.utils import get_column_letter

            # Ensure directory exists
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)

            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Places"

            # Convert to flat dictionaries
            rows = [place.to_flat_dict() for place in places]

            # Get field names
            fieldnames = set()
            for row in rows:
                fieldnames.update(row.keys())
            fieldnames = sorted(fieldnames)

            # Write headers with formatting
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_font = Font(color="FFFFFF", bold=True)

            for col_idx, field in enumerate(fieldnames, 1):
                cell = ws.cell(row=1, column=col_idx, value=field)
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal='center', vertical='center')

            # Write data
            for row_idx, row_data in enumerate(rows, 2):
                for col_idx, field in enumerate(fieldnames, 1):
                    value = row_data.get(field)

                    # Format datetime
                    if isinstance(value, datetime):
                        value = value.strftime('%Y-%m-%d %H:%M:%S')

                    # Handle URLs as hyperlinks
                    if field in ['website', 'maps_url', 'reviews_url', 'owner_link'] and value:
                        cell = ws.cell(row=row_idx, column=col_idx)
                        cell.value = value
                        cell.hyperlink = value
                        cell.font = Font(color="0563C1", underline="single")
                    else:
                        ws.cell(row=row_idx, column=col_idx, value=value)

            # Auto-size columns
            for col_idx, field in enumerate(fieldnames, 1):
                column_letter = get_column_letter(col_idx)
                max_length = len(field)

                for row_idx in range(2, len(rows) + 2):
                    cell_value = ws.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        max_length = max(max_length, len(str(cell_value)))

                # Set width with max cap
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width

            # Enable filters
            ws.auto_filter.ref = ws.dimensions

            # Add metadata sheet
            metadata_ws = wb.create_sheet("Metadata")
            metadata_ws.append(["Export Date", datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
            metadata_ws.append(["Total Places", len(places)])
            metadata_ws.append(["Fields", len(fieldnames)])

            # Save workbook
            wb.save(filepath)

            logger.info(f"Exported {len(places)} places to {filepath}")

        except ImportError:
            logger.error("openpyxl is required for Excel export. Install with: pip install openpyxl")
            raise
        except Exception as e:
            logger.error(f"Error exporting to Excel: {e}")
            raise
