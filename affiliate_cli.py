#!/usr/bin/env python3
"""Affiliate Marketing Research & Strategy Tool - CLI Interface."""

import sys
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown

from src.affiliate.database import (
    get_all_programs,
    get_program_by_name,
    search_programs,
    get_trending_programs,
    compare_programs
)
from src.affiliate.models import ProgramSearchFilters, ProgramVertical, TrafficSource
from src.affiliate.analyzers import calculate_roi_projection, check_compliance, analyze_competition, get_compliance_tips
from src.affiliate.generators import generate_ad_variations
from src.affiliate.templates import get_hooks, get_headlines


# Setup CLI app
app = typer.Typer(
    name="affiliate-tool",
    help="Affiliate Marketing Research & Strategy Tool for SaaS, Finance, and Crypto",
    add_completion=False
)

console = Console()


# ============================================================================
# RESEARCH COMMANDS
# ============================================================================

@app.command()
def research(
    vertical: str = typer.Argument(None, help="Vertical: saas, finance, or crypto"),
    keyword: Optional[str] = typer.Option(None, "--keyword", "-k", help="Search keyword"),
    min_epc: Optional[float] = typer.Option(None, "--min-epc", help="Minimum EPC"),
):
    """
    Research affiliate programs by vertical or keyword.

    Examples:
        affiliate_cli.py research saas
        affiliate_cli.py research finance --min-epc 5.0
        affiliate_cli.py research --keyword email
    """
    console.print("\n[bold cyan]🔍 Affiliate Program Research[/bold cyan]\n")

    # Build filters
    filters = None
    if vertical:
        try:
            vert = ProgramVertical(vertical.lower())
            filters = ProgramSearchFilters(vertical=vert, min_epc=min_epc)
        except ValueError:
            console.print(f"[red]Invalid vertical: {vertical}. Use: saas, finance, or crypto[/red]")
            raise typer.Exit(1)
    elif min_epc:
        filters = ProgramSearchFilters(min_epc=min_epc)

    # Search programs
    from src.affiliate.database.research import search_programs as search_func
    programs = search_func(filters=filters, keyword=keyword)

    if not programs:
        console.print("[yellow]No programs found matching criteria[/yellow]")
        raise typer.Exit(0)

    # Display results
    table = Table(title=f"Found {len(programs)} Programs")
    table.add_column("Program", style="cyan")
    table.add_column("Vertical", style="magenta")
    table.add_column("Commission", style="green")
    table.add_column("Cookie", style="blue")
    table.add_column("EPC", style="yellow")
    table.add_column("Meta", style="white")

    for program in programs:
        compliance_emoji = {
            "green": "✅",
            "yellow": "⚠️",
            "red": "🔴"
        }.get(program.meta_compliance, "❓")

        table.add_row(
            program.name,
            program.vertical.upper(),
            program.commission_rate,
            f"{program.cookie_duration}d",
            f"${program.epc:.2f}" if program.epc else "N/A",
            compliance_emoji
        )

    console.print(table)
    console.print("\n[dim]Use 'info <program-name>' for detailed information[/dim]\n")


@app.command()
def trending():
    """Show trending affiliate programs with best EPC."""
    console.print("\n[bold cyan]📈 Trending Programs (by EPC)[/bold cyan]\n")

    programs = get_trending_programs()

    for i, program in enumerate(programs, 1):
        console.print(f"[bold]{i}. {program.name}[/bold] - ${program.epc:.2f} EPC")
        console.print(f"   {program.commission_rate} | {program.vertical}")
        console.print()


@app.command()
def info(program_name: str = typer.Argument(..., help="Program name")):
    """Get detailed information about a specific program."""
    program = get_program_by_name(program_name)

    if not program:
        console.print(f"[red]Program not found: {program_name}[/red]")
        console.print("\n[dim]Use 'research' to see available programs[/dim]")
        raise typer.Exit(1)

    # Build info panel
    info_text = f"""
**{program.name}** by {program.company}

**Vertical:** {program.vertical.upper()}
**Description:** {program.description or 'N/A'}

**Commission Structure:**
- Type: {program.commission_type}
- Rate: {program.commission_rate}
- Details: {program.commission_details or 'N/A'}

**Terms:**
- Cookie Duration: {program.cookie_duration} days
- Payout: {program.payout_frequency} (min ${program.payout_threshold or 0})

**Performance Metrics:**
- EPC: ${program.epc or 0:.2f}
- Est. Conversion Rate: {program.conversion_rate or 0}%
- Avg Order Value: ${program.average_order_value or 0:.2f}

**Meta Compliance:** {program.meta_compliance.upper()}
{chr(10).join(f"  ⚠️ {r}" for r in program.meta_restrictions) if program.meta_restrictions else "  ✅ No major restrictions"}

**Recommended Angles:**
{chr(10).join(f"  • {angle}" for angle in program.recommended_angles[:3])}

**Application:**
- URL: {program.application_url or 'Contact directly'}
- Approval Time: {program.approval_time or 'Varies'}
"""

    console.print(Panel(Markdown(info_text), title=f"[bold]{program.name}[/bold]", border_style="cyan"))


@app.command()
def compare(
    program1: str = typer.Argument(..., help="First program name"),
    program2: str = typer.Argument(..., help="Second program name"),
):
    """Compare two affiliate programs side-by-side."""
    console.print(f"\n[bold cyan]⚖️  Comparing {program1} vs {program2}[/bold cyan]\n")

    comparison = compare_programs(program1, program2)

    if not comparison:
        console.print("[red]One or both programs not found[/red]")
        raise typer.Exit(1)

    # Display comparison
    table = Table(title="Program Comparison")
    table.add_column("Metric", style="cyan")
    table.add_column(program1, style="green")
    table.add_column(program2, style="yellow")
    table.add_column("Winner", style="magenta")

    table.add_row(
        "Commission",
        comparison.program1.commission_rate,
        comparison.program2.commission_rate,
        comparison.commission_winner
    )
    table.add_row(
        "Cookie Duration",
        f"{comparison.program1.cookie_duration}d",
        f"{comparison.program2.cookie_duration}d",
        comparison.cookie_winner
    )
    table.add_row(
        "EPC",
        f"${comparison.program1.epc or 0:.2f}",
        f"${comparison.program2.epc or 0:.2f}",
        comparison.epc_winner or "N/A"
    )
    table.add_row(
        "Meta Compliance",
        comparison.program1.meta_compliance,
        comparison.program2.meta_compliance,
        comparison.compliance_winner
    )

    console.print(table)
    console.print(f"\n[bold]Recommendation:[/bold] {comparison.recommendation}")
    console.print(f"[dim]{comparison.reasoning}[/dim]\n")


# ============================================================================
# ANALYSIS COMMANDS
# ============================================================================

@app.command()
def roi(
    program_name: str = typer.Argument(..., help="Program name"),
    budget: float = typer.Option(..., "--budget", "-b", help="Ad budget in dollars"),
    traffic_source: str = typer.Option("meta", "--source", "-s", help="Traffic source (meta, google, tiktok)"),
):
    """Calculate ROI projection for a program."""
    console.print(f"\n[bold cyan]💰 ROI Projection for {program_name}[/bold cyan]\n")

    program = get_program_by_name(program_name)
    if not program:
        console.print(f"[red]Program not found: {program_name}[/red]")
        raise typer.Exit(1)

    try:
        source = TrafficSource(traffic_source.lower())
    except ValueError:
        console.print(f"[red]Invalid traffic source: {traffic_source}[/red]")
        raise typer.Exit(1)

    projection = calculate_roi_projection(program, budget, source)

    # Display scenarios
    table = Table(title=f"ROI Projection - ${budget} Budget on {source.upper()}")
    table.add_column("Scenario", style="cyan")
    table.add_column("Impressions", style="blue")
    table.add_column("Clicks", style="yellow")
    table.add_column("Conversions", style="green")
    table.add_column("Revenue", style="green")
    table.add_column("ROI", style="magenta")

    for scenario_name, scenario in [
        ("Conservative", projection.conservative),
        ("Moderate", projection.moderate),
        ("Optimistic", projection.optimistic)
    ]:
        roi_color = "green" if scenario.roi_percentage >= 50 else "yellow" if scenario.roi_percentage >= 0 else "red"

        table.add_row(
            scenario_name,
            f"{scenario.impressions:,}",
            f"{scenario.clicks:,}",
            str(scenario.conversions),
            f"${scenario.gross_revenue:,.2f}",
            f"[{roi_color}]{scenario.roi_percentage:.1f}%[/{roi_color}]"
        )

    console.print(table)

    # Sensitivity analysis
    console.print("\n[bold]Sensitivity Analysis:[/bold]")
    for key, value in projection.sensitivity.items():
        console.print(f"  • {value}")

    # Recommendation
    console.print(f"\n[bold]Recommendation:[/bold]\n{projection.recommendation}\n")


@app.command()
def compliance(
    program_name: str = typer.Argument(..., help="Program name"),
    ad_text: Optional[str] = typer.Option(None, "--text", "-t", help="Ad text to check"),
):
    """Check Meta ads compliance for a program or specific ad text."""
    console.print(f"\n[bold cyan]✅ Compliance Check: {program_name}[/bold cyan]\n")

    program = get_program_by_name(program_name)
    if not program:
        console.print(f"[red]Program not found: {program_name}[/red]")
        raise typer.Exit(1)

    if ad_text:
        # Check specific ad text
        status, notes = check_compliance(program, ad_text)

        status_display = {
            "approved": "[green]✅ APPROVED[/green]",
            "warning": "[yellow]⚠️  WARNING[/yellow]",
            "rejected": "[red]🔴 REJECTED[/red]"
        }.get(status, status)

        console.print(f"[bold]Status:[/bold] {status_display}\n")
        console.print("[bold]Notes:[/bold]")
        for note in notes:
            console.print(f"  {note}")
    else:
        # Show general compliance tips
        tips = get_compliance_tips(program)

        console.print(f"[bold]Meta Compliance Level:[/bold] {program.meta_compliance.upper()}\n")

        if program.meta_restrictions:
            console.print("[bold]Platform Restrictions:[/bold]")
            for restriction in program.meta_restrictions:
                console.print(f"  ⚠️  {restriction}")
            console.print()

        console.print("[bold]Compliance Tips:[/bold]")
        for tip in tips:
            console.print(f"  {tip}")

    console.print()


@app.command()
def competition(
    program_name: str = typer.Argument(..., help="Program name"),
    region: str = typer.Option("United States", "--region", "-r", help="Geographic region"),
):
    """Analyze competition level for a program."""
    console.print(f"\n[bold cyan]🎯 Competition Analysis: {program_name}[/bold cyan]\n")

    program = get_program_by_name(program_name)
    if not program:
        console.print(f"[red]Program not found: {program_name}[/red]")
        raise typer.Exit(1)

    analysis = analyze_competition(program, region)

    # Display analysis
    level_color = {
        "low": "green",
        "medium": "yellow",
        "high": "red"
    }.get(analysis.competition_level, "white")

    console.print(f"[bold]Competition Level:[/bold] [{level_color}]{analysis.competition_level.upper()}[/{level_color}]")
    console.print(f"[bold]Estimated CPM:[/bold] {analysis.estimated_cpm}")
    console.print(f"[bold]Recommended Budget:[/bold] {analysis.estimated_budget_needed}\n")

    if analysis.saturated_angles:
        console.print("[bold red]⚠️  Saturated Angles (Avoid):[/bold red]")
        for angle in analysis.saturated_angles:
            console.print(f"  ❌ {angle}")
        console.print()

    if analysis.opportunity_angles:
        console.print("[bold green]✅ Opportunity Angles:[/bold green]")
        for angle in analysis.opportunity_angles:
            console.print(f"  ✓ {angle}")
        console.print()

    console.print(f"[bold]Strategy:[/bold]\n{analysis.recommended_strategy}\n")


# ============================================================================
# GENERATION COMMANDS
# ============================================================================

@app.command()
def ads(
    program_name: str = typer.Argument(..., help="Program name"),
    count: int = typer.Option(5, "--count", "-n", help="Number of variations"),
    angle: Optional[str] = typer.Option(None, "--angle", "-a", help="Marketing angle"),
):
    """Generate ad copy variations for a program."""
    console.print(f"\n[bold cyan]📝 Generating Ad Copy for {program_name}[/bold cyan]\n")

    program = get_program_by_name(program_name)
    if not program:
        console.print(f"[red]Program not found: {program_name}[/red]")
        raise typer.Exit(1)

    variations = generate_ad_variations(program, count, angle)

    for i, var in enumerate(variations, 1):
        status_emoji = {
            "approved": "✅",
            "warning": "⚠️",
            "rejected": "🔴"
        }.get(var.compliance_status, "❓")

        console.print(Panel(
            f"[bold]Hook Type:[/bold] {var.hook_type}\n"
            f"[bold]Angle:[/bold] {var.angle}\n\n"
            f"[bold]Primary Text:[/bold]\n{var.primary_text}\n\n"
            f"[bold]Headline:[/bold] {var.headline}\n"
            f"[bold]Description:[/bold] {var.description or 'N/A'}\n"
            f"[bold]CTA:[/bold] {var.cta_button}\n\n"
            f"[bold]Compliance:[/bold] {status_emoji} {var.compliance_status.upper()}\n"
            + (f"[dim]{chr(10).join(var.compliance_notes)}[/dim]" if var.compliance_notes else ""),
            title=f"[bold cyan]Variation {i}[/bold cyan]",
            border_style="cyan"
        ))
        console.print()


@app.command()
def hooks(
    vertical: str = typer.Argument(..., help="Vertical: saas, finance, or crypto"),
    hook_type: Optional[str] = typer.Option(None, "--type", "-t", help="Hook type (curiosity, problem, story, educational)"),
    count: int = typer.Option(10, "--count", "-n", help="Number of hooks"),
):
    """Get hook templates for a vertical."""
    console.print(f"\n[bold cyan]🎣 Hooks for {vertical.upper()}[/bold cyan]\n")

    try:
        vert = ProgramVertical(vertical.lower())
    except ValueError:
        console.print(f"[red]Invalid vertical: {vertical}[/red]")
        raise typer.Exit(1)

    from src.affiliate.models import HookType
    hook_type_enum = None
    if hook_type:
        try:
            hook_type_enum = HookType(hook_type.lower())
        except ValueError:
            console.print(f"[red]Invalid hook type: {hook_type}[/red]")
            raise typer.Exit(1)

    hooks_list = get_hooks(vert, hook_type_enum, count)

    for i, hook in enumerate(hooks_list, 1):
        console.print(f"{i}. {hook}")

    console.print()


@app.command()
def headlines(
    intent: str = typer.Option("benefit", "--intent", "-i", help="Intent: curiosity, benefit, social_proof, urgency"),
    count: int = typer.Option(10, "--count", "-n", help="Number of headlines"),
):
    """Get headline templates by intent."""
    console.print(f"\n[bold cyan]📰 Headlines ({intent})[/bold cyan]\n")

    headlines_list = get_headlines(intent, count)

    for i, headline in enumerate(headlines_list, 1):
        console.print(f"{i}. {headline}")

    console.print()


@app.command()
def version():
    """Show version information."""
    console.print("[bold cyan]Affiliate Marketing Research & Strategy Tool[/bold cyan]")
    console.print(f"Version: [green]1.0.0[/green]")
    console.print(f"Python: [yellow]{sys.version.split()[0]}[/yellow]")


if __name__ == "__main__":
    app()
