# src/commands/general_commands.py

from rich.panel import Panel
import os
from .base_command import BaseCommand
from src.references import REFERENCES

console = Console()

class GeneralCommands(BaseCommand):
    def __init__(self, tutorial_manager):
        super().__init__("general", "General commands for the simulator")
        self.tutorial_manager = tutorial_manager
        self.add_subcommand("clear", "Clear the console", self._clear)

    def execute(self, *args):
        if not args:
            self.show_help()
            return

        subcommand = args[0]
        if subcommand in self.subcommands:
            handler = self.subcommands[subcommand]["handler"]
            handler(*args[1:])
        else:
            console.print(f"[bold red]Unknown subcommand: {subcommand}[/bold red]")
            self.show_help()

    def _clear(self, *args):
        """Clears the console."""
        os.system('cls' if os.name == 'nt' else 'clear')

class HelpCommand(BaseCommand):
    def __init__(self, tutorial_manager, command_executor):
        super().__init__("help", "Show available commands and their descriptions")
        self.tutorial_manager = tutorial_manager
        self.command_executor = command_executor

    def execute(self, *args):
        console.print("[bold]Available Commands:[/bold]")
        for command_name, command_instance in self.command_executor.commands.items():
            console.print(f"\n[bold blue]{command_instance.name}[/bold blue]: {command_instance.description}")
            if command_instance.subcommands:
                table = Table(show_header=True, header_style="bold cyan")
                table.add_column("Subcommand", style="dim", width=30)
                table.add_column("Description")
                for sub_name, sub_info in command_instance.subcommands.items():
                    table.add_row(sub_name, sub_info["description"])
                console.print(table)

class ExitCommand(BaseCommand):
    def __init__(self, tutorial_manager):
        super().__init__("exit", "Exit the simulator")
        self.tutorial_manager = tutorial_manager

    def execute(self, *args):
        raise SystemExit

class DocsCommand(BaseCommand):
    def __init__(self, tutorial_manager):
        super().__init__("docs", "Show documentation for the current tutorial step")
        self.tutorial_manager = tutorial_manager

    def execute(self, *args):
        if not self.tutorial_manager.active_tutorial:
            console.print("[bold yellow]No active tutorial. No docs to show.[/bold yellow]")
            return

        step = self.tutorial_manager.active_tutorial["steps"][self.tutorial_manager.tutorial_step]
        ref_id = step.get("reference_id")

        if not ref_id:
            console.print("[bold yellow]No documentation reference for this step.[/bold yellow]")
            return

        reference = REFERENCES.get(ref_id)
        if not reference:
            console.print(f"[bold red]Error: Reference '{ref_id}' not found.[/bold red]")
            return

        quote = reference.get('quote')
        if quote:
            console.print(Panel(quote, title="Documentation", border_style="green", expand=False))
        else:
            console.print("[bold yellow]No quote available for this reference.[/bold yellow]")
