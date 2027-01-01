from rich.console import Console
from rich.table import Table

from producer.calculator import add, subtract, mul, div


def show_calculations(a: int, b: int) -> None:
    table = Table(title="Calculator Results")

    table.add_column("Operation", style="cyan")
    table.add_column("Expression", justify="right")
    table.add_column("Result", justify="right", style="green")

    operations = [
        ("Addition", f"{a} + {b}", add(a, b)),
        ("Subtraction", f"{a} - {b}", subtract(a, b)),
        ("Multiplication", f"{a} * {b}", mul(a, b)),
        ("Division", f"{a} // {b}", div(a, b)),
    ]

    for name, expression, result in operations:
        table.add_row(name, expression, str(result))

    Console().print(table)
