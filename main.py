import wmi
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm

console = Console()


def list_printers():
    """List all installed printers with indexes."""
    c = wmi.WMI()
    printers = c.Win32_Printer()
    table = Table(title="Installed Printers", show_lines=True)
    table.add_column("Index", justify="center", style="cyan", no_wrap=True)
    table.add_column("Printer Name", style="green")

    for idx, p in enumerate(printers):
        table.add_row(str(idx), p.Name)

    console.print(table)
    return printers


def remove_printer(printer_name: str):
    """Remove a printer by name."""
    c = wmi.WMI()
    for printer in c.Win32_Printer(Name=printer_name):
        try:
            printer.Delete_()
            console.print(
                f"[bold green]✅ Printer '{printer_name}' removed successfully.[/]"
            )
        except Exception as e:
            console.print(
                f"[bold red]❌ Failed to remove printer '{printer_name}': {e}[/]"
            )


def main():
    console.print("[bold yellow]🖨 Printer Manager CLI[/]\n")

    while True:
        printers = list_printers()
        if not printers:
            console.print("[red]No printers installed![/]")
            break

        choice = Prompt.ask(
            "Enter the printer [cyan]index[/cyan] to remove (or 'q' to quit)"
        )

        if choice.lower() == "q":
            console.print("[bold blue]👋 Goodbye![/]")
            break

        if not choice.isdigit() or int(choice) >= len(printers):
            console.print("[red]⚠️ Invalid choice![/]")
            continue

        idx = int(choice)
        printer_name = printers[idx].Name

        confirm = Confirm.ask(
            f"Are you sure you want to remove [cyan]{printer_name}[/]?"
        )
        if confirm:
            remove_printer(printer_name)
        else:
            console.print("[yellow]❎ Cancelled.[/]\n")


if __name__ == "__main__":
    main()
