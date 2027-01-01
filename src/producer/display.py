from rich.console import Console
from rich.table import Table


def display_results(results: dict[str, int]) -> None:
    table = Table(title="Calculator Results")

    table.add_column("Operation", style="cyan")
    table.add_column("Result", justify="right", style="green")

    for operation, result in results.items():
        table.add_row(operation, str(result))

    Console().print(table)
