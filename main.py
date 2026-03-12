#!/usr/bin/env python3
"""
SDLC CrewAI Enterprise Pipeline
Main entry point for the Software Development Life Cycle automation pipeline.

Usage:
    python main.py --requirements inputs/requirements.txt
    python main.py --requirements inputs/requirements.txt --phase all
    python main.py --requirements inputs/requirements.txt --phase requirements
    python main.py --help
"""
import os
import sys
import io
import argparse
import time
from pathlib import Path
import warnings
warnings.filterwarnings("ignore", message="Valid config keys have changed in V2")

# == Windows UTF-8 fix (must run before ANY other import) ====================
# When output is redirected (> file.txt), Windows uses the cp1252 codec which
# cannot encode box-drawing characters or emoji. Wrapping the raw buffer in a
# UTF-8 TextIOWrapper fixes this. The errors="replace" fallback prevents crashes
# if any truly un-encodable byte slips through.
# We also patch crewai's LLM stream wrapper which hijacks sys.stdout.
if sys.platform == "win32":
    _utf8_stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    _utf8_stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    sys.stdout = _utf8_stdout
    sys.stderr = _utf8_stderr
    os.environ["PYTHONIOENCODING"] = "utf-8"
# -------------------------------------------------------------------------

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from loguru import logger
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from utils.logger import setup_logger
from utils.config_loader import load_pipeline_config, get_anthropic_api_key, get_claude_model, load_environment
from utils.file_utils import create_project_structure, ensure_directory
from crews.sdlc_crew import SDLCCrew
from models.base_models import PipelineConfig


def _make_console() -> Console:
    """
    Create a Rich Console that works correctly on Windows whether output goes
    to the terminal or is redirected to a file (> RunOutput.txt).

    The key issue: Rich's legacy Windows renderer (used when stdout is NOT a
    real TTY) routes output through crewai's LLM stream wrapper, which holds a
    reference to the original cp1252-encoded stdout. Passing our UTF-8-wrapped
    stdout explicitly to Console bypasses that code path entirely.
    """
    return Console(
        file=sys.stdout,        # use our UTF-8 wrapped stdout explicitly
        force_terminal=False,   # let Rich detect TTY vs redirect correctly
        force_jupyter=False,
        highlight=False,        # avoids extra markup in plain-text log files
        safe_box=True,          # ASCII fallback for box chars if needed
        emoji=False,            # disable emoji -- safest for cross-platform files
    )


console = _make_console()

BANNER = """
SDLC CrewAI Enterprise Pipeline
Powered by Anthropic Claude & CrewAI

Phases: Requirements -> User Stories -> Jira -> Architecture
        Database -> Frontend -> Backend -> Integration
        Testing -> Security -> Performance -> Code Review
        Bug Fix -> Refactor -> DevOps -> Documentation
"""

VALID_PHASES = [
    "all",
    "requirements",
    "user_stories",
    "jira",
    "architecture",
    "database",
    "frontend",
    "backend_domain",
    "backend_application",
    "backend_infrastructure",
    "backend_api_layer",
    "integration",
    "testing",
    "security",
    "performance",
    "code_review",
    "bug_fix",
    "refactor",
    "devops",
    "documentation",
]


def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="SDLC CrewAI Enterprise Pipeline - AI-powered Software Development Life Cycle",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run full pipeline
  python main.py --requirements inputs/requirements.txt

  # Run specific phase only
  python main.py --requirements inputs/requirements.txt --phase architecture

  # Run with custom env file
  python main.py --requirements inputs/requirements.txt --env .env.production

  # Verbose output
  python main.py --requirements inputs/requirements.txt --verbose
        """,
    )

    parser.add_argument(
        "--requirements",
        "-r",
        type=str,
        default="inputs/requirements.txt",
        help="Path to requirements text file (default: inputs/requirements.txt)",
    )

    parser.add_argument(
        "--phase",
        "-p",
        type=str,
        default="all",
        choices=VALID_PHASES,
        help="Which phase to run (default: all)",
    )

    parser.add_argument(
        "--env",
        "-e",
        type=str,
        default=".env",
        help="Path to environment file (default: .env)",
    )

    parser.add_argument(
        "--output-dir",
        "-o",
        type=str,
        default="outputs",
        help="Output directory (default: outputs)",
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        default=False,
        help="Enable verbose output",
    )

    parser.add_argument(
        "--log-level",
        type=str,
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Log level (default: INFO)",
    )

    return parser.parse_args()


def validate_setup(args: argparse.Namespace) -> None:
    """Validate environment and configuration before running."""
    errors = []
    warnings = []

    # Check requirements file
    req_path = Path(args.requirements)
    if not req_path.exists():
        errors.append(f"Requirements file not found: {args.requirements}")
        errors.append(f"  -> Create the file or use: python main.py --requirements path/to/file.txt")

    # Check API key
    api_key = os.getenv("ANTHROPIC_API_KEY", "")
    if not api_key or api_key == "your_anthropic_api_key_here":
        errors.append("ANTHROPIC_API_KEY is not configured")
        errors.append("  -> Add it to your .env file: ANTHROPIC_API_KEY=sk-ant-...")

    # Check Jira config (optional)
    if not os.getenv("JIRA_URL"):
        warnings.append("JIRA_URL not configured - Jira Agent will run in offline mode")

    # Display warnings
    if warnings:
        console.print("\n[yellow]WARN  Warnings:[/yellow]")
        for w in warnings:
            console.print(f"  [yellow]{w}[/yellow]")

    # Display errors and exit
    if errors:
        console.print("\n[red]FAIL Configuration Errors:[/red]")
        for e in errors:
            console.print(f"  [red]{e}[/red]")
        console.print("\n[dim]Run 'cp .env.example .env' and configure your settings[/dim]")
        sys.exit(1)


def display_config(config: PipelineConfig) -> None:
    """Display current configuration in a nice table."""
    table = Table(title="Pipeline Configuration", show_header=True)
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Requirements File", config.requirements_file)
    table.add_row("Database", config.database_type.value.upper())
    table.add_row("Frontend", config.frontend_type.value.upper())
    table.add_row("Backend", config.backend_type.value.upper())
    table.add_row("Output Directory", config.output_dir)
    table.add_row("Jira URL", config.jira_url or "Not configured (offline mode)")
    table.add_row("Jira Project Key", config.jira_project_key)

    console.print(table)


def run_single_phase(crew: SDLCCrew, phase: str, config: PipelineConfig) -> None:
    """Run a single pipeline phase."""
    phase_map = {
        "requirements": lambda: crew.run_phase_1_requirements(),
        "user_stories": lambda: crew.run_phase_2_user_stories(""),
        "jira": lambda: crew.run_phase_3_jira_import(""),
        "architecture": lambda: crew.run_phase_4_architecture(),
        "database": lambda: crew.run_phase_5_database(),
        "frontend": lambda: crew.run_phase_6_frontend(),
        "backend_domain": lambda: crew.run_phase_7a_backend_domain(),
        "backend_application": lambda: crew.run_phase_7b_backend_application(),
        "backend_infrastructure": lambda: crew.run_phase_7c_backend_infrastructure(),
        "backend_api_layer": lambda: crew.run_phase_7d_backend_api_layer(),
        "integration": lambda: crew.run_phase_8_integration(),
        "testing": lambda: crew.run_phase_9_testing(),
        "security": lambda: crew.run_phase_10_security(),
        "performance": lambda: crew.run_phase_11_performance(),
        "code_review": lambda: crew.run_phase_12_code_review("System architecture summary"),
        "bug_fix": lambda: crew.run_phase_13_bug_fix("Code review findings"),
        "refactor": lambda: crew.run_phase_14_refactor("System architecture summary"),
        "devops": lambda: crew.run_phase_15_devops(),
        "documentation": lambda: crew.run_phase_16_documentation(),
    }

    if phase not in phase_map:
        console.print(f"[red]Unknown phase: {phase}[/red]")
        sys.exit(1)

    console.print(f"[cyan]Running phase: {phase}[/cyan]")
    phase_map[phase]()
    console.print(f"[green]Phase '{phase}' completed![/green]")


def display_results_summary(crew: SDLCCrew) -> None:
    """Display a summary of results."""
    results = crew.pipeline_result.agent_results

    table = Table(title="Pipeline Execution Summary", show_header=True)
    table.add_column("Agent", style="cyan")
    table.add_column("Status", style="white")
    table.add_column("Time (s)", style="yellow")
    table.add_column("Output", style="dim")

    for result in results:
        status = "OK   Success" if result.status == "success" else "FAIL Failed"
        status_style = "green" if result.status == "success" else "red"
        table.add_row(
            result.agent_name,
            f"[{status_style}]{status}[/{status_style}]",
            str(result.execution_time_seconds),
            result.output_file or "N/A",
        )

    console.print(table)


def create_sample_requirements() -> None:
    """Create a sample requirements file if it doesn't exist."""
    sample_path = Path("inputs/requirements.txt")
    ensure_directory("inputs")

    if not sample_path.exists():
        sample_content = """Build an online bookstore.
Users should be able to:
- register
- login
- search books
- purchase books
- view order history

Additional Requirements:
- Secure payment processing
- Book reviews and ratings
- Admin panel for book management
- Email notifications for orders
- Shopping cart functionality
- Wishlist feature
- Book recommendations
- Author pages
- Category browsing
- Search by author, title, ISBN
"""
        with open(sample_path, "w") as f:
            f.write(sample_content)

        logger.info(f"Created sample requirements file: {sample_path}")


def main() -> int:
    """Main entry point."""
    # Display banner
    console.print(Panel(BANNER, style="blue"))

    # Parse arguments
    args = parse_arguments()

    # Setup logging
    setup_logger(log_level=args.log_level)

    # Load environment
    load_environment(args.env)

    # Create sample requirements if needed
    create_sample_requirements()

    # Validate setup
    validate_setup(args)

    # Load pipeline config
    try:
        config = load_pipeline_config(args.requirements)
        config.verbose = args.verbose or config.verbose
        config.output_dir = args.output_dir
    except Exception as e:
        console.print(f"[red]Configuration error: {e}[/red]")
        return 1

    # Display configuration
    display_config(config)

    # Get Claude model
    model = get_claude_model()
    console.print(f"\n[dim]Using model: {model}[/dim]\n")

    # Create project structure
    create_project_structure(".")

    # Initialize pipeline
    try:
        crew = SDLCCrew(config=config, model=model)
    except Exception as e:
        console.print(f"[red]Failed to initialize pipeline: {e}[/red]")
        logger.exception("Pipeline initialization failed")
        return 1

    # Run pipeline
    start_time = time.time()

    try:
        if args.phase == "all":
            console.print("[bold green]Starting Full SDLC Pipeline...[/bold green]\n")
            result = crew.run_full_pipeline()
        else:
            console.print(f"[bold green]Running Phase: {args.phase}[/bold green]\n")
            run_single_phase(crew, args.phase, config)
            result = crew.pipeline_result

    except KeyboardInterrupt:
        console.print("\n[yellow]Pipeline interrupted by user[/yellow]")
        return 130
    except Exception as e:
        console.print(f"\n[red]Pipeline failed with error: {e}[/red]")
        logger.exception("Pipeline execution failed")
        return 1

    # Display results
    elapsed = time.time() - start_time
    console.print("\n")
    display_results_summary(crew)

    console.print(
        Panel(
            f"[green]Pipeline completed in {elapsed:.1f}s[/green]\n"
            f"Successful: {crew.pipeline_result.successful_agents} | "
            f"Failed: {crew.pipeline_result.failed_agents}\n\n"
            f"Outputs : {config.output_dir}/\n"
            f"Report  : reports/pipeline_execution_report.md",
            title="Pipeline Complete",
            style="green",
        )
    )

    return 0 if crew.pipeline_result.failed_agents == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
