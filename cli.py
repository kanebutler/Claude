#!/usr/bin/env python3
"""Command-line interface for Google Maps Scraper."""

import asyncio
import sys
from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
import logging

from src.scraper import GoogleMapsScraper, Place, SearchFilters
from src.scraper.search import SearchQuery, parse_bulk_queries
from src.exporters import CSVExporter, ExcelExporter, JSONExporter
from src.utils import RateLimiter, ProxyManager
from config import settings, create_output_dir

# Setup CLI app
app = typer.Typer(
    name="google-maps-scraper",
    help="A comprehensive tool for scraping business data from Google Maps",
    add_completion=False
)

console = Console()


def setup_logging(verbose: bool = False):
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


def export_results(places: list[Place], output: str, format: str):
    """Export results to file."""
    if not places:
        console.print("[yellow]No results to export[/yellow]")
        return

    create_output_dir()

    try:
        if format == "csv":
            CSVExporter.export(places, output)
        elif format == "xlsx" or format == "excel":
            ExcelExporter.export(places, output)
        elif format == "json":
            JSONExporter.export(places, output)
        elif format == "jsonl":
            JSONExporter.export_jsonl(places, output)
        else:
            console.print(f"[red]Unknown format: {format}[/red]")
            return

        console.print(f"[green]✓[/green] Exported {len(places)} places to {output}")

    except Exception as e:
        console.print(f"[red]Export failed: {e}[/red]")
        raise typer.Exit(1)


def display_results(places: list[Place], limit: int = 20):
    """Display results in a table."""
    if not places:
        console.print("[yellow]No results found[/yellow]")
        return

    table = Table(title=f"Google Maps Results ({len(places)} places)")
    table.add_column("Name", style="cyan", no_wrap=False)
    table.add_column("Category", style="magenta")
    table.add_column("Rating", style="yellow")
    table.add_column("Reviews", style="blue")
    table.add_column("Phone", style="green")
    table.add_column("Website", style="blue")

    for place in places[:limit]:
        table.add_row(
            place.name,
            place.category,
            f"{place.rating:.1f}" if place.rating else "N/A",
            str(place.reviews_count),
            place.phone or "N/A",
            place.website[:30] + "..." if place.website and len(place.website) > 30 else (place.website or "N/A")
        )

    console.print(table)

    if len(places) > limit:
        console.print(f"[dim]... and {len(places) - limit} more results[/dim]")


@app.command()
def search(
    query: str = typer.Argument(..., help="Search query (e.g., 'restaurants', 'hotels')"),
    location: Optional[str] = typer.Option(None, "--location", "-l", help="Location (e.g., 'New York, NY')"),
    limit: int = typer.Option(20, "--limit", "-n", help="Maximum number of results"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Output format (csv, xlsx, json, jsonl)"),
    min_rating: Optional[float] = typer.Option(None, "--min-rating", help="Minimum rating (0-5)"),
    has_website: bool = typer.Option(False, "--has-website", help="Only include places with websites"),
    has_phone: bool = typer.Option(False, "--has-phone", help="Only include places with phone numbers"),
    delay: Optional[float] = typer.Option(None, "--delay", help="Delay between requests in seconds"),
    proxy: Optional[str] = typer.Option(None, "--proxy", help="Proxy URL or file path"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose logging"),
    display: bool = typer.Option(True, "--display/--no-display", help="Display results in terminal"),
):
    """
    Search for places on Google Maps.

    Examples:
        cli.py search "restaurants" --location "New York, NY" --limit 100
        cli.py search "hotels" --location "Los Angeles" --min-rating 4.0 --has-website
        cli.py search "coffee shops" --location "Seattle" --output results.xlsx --format xlsx
    """
    setup_logging(verbose)

    # Build search query
    search_query = SearchQuery(query=query, location=location)

    # Build filters
    filters = None
    if any([min_rating, has_website, has_phone]):
        filters = SearchFilters(
            min_rating=min_rating,
            has_website=has_website if has_website else None,
            has_phone=has_phone if has_phone else None
        )

    # Setup rate limiter
    rate_limiter = RateLimiter(
        requests_per_minute=settings.REQUESTS_PER_MINUTE,
        min_delay=delay or settings.DEFAULT_DELAY,
        max_delay=(delay or settings.DEFAULT_DELAY) + 2
    )

    # Setup proxy manager
    proxy_manager = None
    if proxy:
        if Path(proxy).is_file():
            proxy_manager = ProxyManager(proxy_list_file=proxy)
        else:
            proxy_manager = ProxyManager(proxy_url=proxy)

    async def run_search():
        async with GoogleMapsScraper(rate_limiter=rate_limiter, proxy_manager=proxy_manager) as scraper:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                progress.add_task(description=f"Searching for '{search_query}'...", total=None)
                places = await scraper.search(search_query, limit=limit, filters=filters)
                return places

    try:
        # Run the search
        places = asyncio.run(run_search())

        # Display results
        if display:
            display_results(places)

        # Export if output file specified
        if output:
            export_results(places, output, format)
        elif not display:
            console.print("[yellow]No output file specified and display disabled[/yellow]")

    except Exception as e:
        console.print(f"[red]Search failed: {e}[/red]")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def place(
    place_id: str = typer.Option(..., "--id", help="Google Place ID"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output file path"),
    format: str = typer.Option("json", "--format", "-f", help="Output format (csv, xlsx, json)"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose logging"),
):
    """
    Get detailed information for a specific place by ID.

    Example:
        cli.py place --id "ChIJN1t_tDeuEmsRUsoyG83frY4" --output place.json
    """
    setup_logging(verbose)

    async def get_place():
        async with GoogleMapsScraper() as scraper:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                progress.add_task(description=f"Fetching place {place_id}...", total=None)
                return await scraper.get_place_by_id(place_id)

    try:
        place_obj = asyncio.run(get_place())

        if not place_obj:
            console.print(f"[red]Place not found: {place_id}[/red]")
            raise typer.Exit(1)

        # Display
        display_results([place_obj])

        # Export if output file specified
        if output:
            export_results([place_obj], output, format)

    except Exception as e:
        console.print(f"[red]Failed to fetch place: {e}[/red]")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def bulk(
    input: str = typer.Option(..., "--input", "-i", help="Input file (CSV or TXT)"),
    output: str = typer.Option(..., "--output", "-o", help="Output directory or file"),
    format: str = typer.Option("csv", "--format", "-f", help="Output format (csv, xlsx, json, jsonl)"),
    limit_per_query: int = typer.Option(20, "--limit", "-n", help="Max results per query"),
    delay: Optional[float] = typer.Option(None, "--delay", help="Delay between requests in seconds"),
    proxy: Optional[str] = typer.Option(None, "--proxy", help="Proxy URL or file path"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose logging"),
):
    """
    Perform bulk search from a file containing multiple queries.

    Input file formats:
        CSV: query,location
        TXT: query|location (one per line)

    Example:
        cli.py bulk --input queries.csv --output results/ --format json
    """
    setup_logging(verbose)

    # Parse queries from file
    queries = parse_bulk_queries(input)

    if not queries:
        console.print("[red]No queries found in input file[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Loaded {len(queries)} queries from {input}[/green]")

    # Setup rate limiter
    rate_limiter = RateLimiter(
        requests_per_minute=settings.REQUESTS_PER_MINUTE,
        min_delay=delay or settings.DEFAULT_DELAY,
        max_delay=(delay or settings.DEFAULT_DELAY) + 2
    )

    # Setup proxy manager
    proxy_manager = None
    if proxy:
        if Path(proxy).is_file():
            proxy_manager = ProxyManager(proxy_list_file=proxy)
        else:
            proxy_manager = ProxyManager(proxy_url=proxy)

    async def run_bulk_search():
        async with GoogleMapsScraper(rate_limiter=rate_limiter, proxy_manager=proxy_manager) as scraper:
            with Progress(console=console) as progress:
                task = progress.add_task(
                    f"[cyan]Processing {len(queries)} queries...",
                    total=len(queries)
                )

                results = await scraper.bulk_search(queries, limit_per_query=limit_per_query)

                progress.update(task, completed=len(queries))
                return results

    try:
        # Run bulk search
        results = asyncio.run(run_bulk_search())

        # Combine all results
        all_places = []
        for places in results.values():
            all_places.extend(places)

        console.print(f"[green]✓[/green] Found {len(all_places)} total places")

        # Determine output path
        output_path = Path(output)
        if output_path.is_dir() or not output_path.suffix:
            # Output is a directory
            output_path.mkdir(parents=True, exist_ok=True)
            filename = f"bulk_results.{format}"
            output_file = output_path / filename
        else:
            output_file = output_path

        # Export
        export_results(all_places, str(output_file), format)

    except Exception as e:
        console.print(f"[red]Bulk search failed: {e}[/red]")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def version():
    """Show version information."""
    console.print("[bold cyan]Google Maps Scraper[/bold cyan]")
    console.print(f"Version: [green]1.0.0[/green]")
    console.print(f"Python: [yellow]{sys.version.split()[0]}[/yellow]")


if __name__ == "__main__":
    app()
