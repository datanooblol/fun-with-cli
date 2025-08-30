"""Settings module for theme management."""

from rich.console import Console
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from .config import get_color, set_theme, get_current_theme, THEMES
from .banner import show_banner

console = Console()

def settings_menu():
    """Display settings menu for theme selection with immediate preview."""
    # Build theme choices with current theme indicator
    choices = []
    theme_options = [("blue", "🔵"), ("green", "🟢"), ("purple", "🟣")]
    
    for theme_name, emoji in theme_options:
        label = f"{emoji} {theme_name.title()}"
        if theme_name == get_current_theme():
            label += " (Current)"
        choices.append(Choice(theme_name, label))
    
    # Display theme selection menu
    new_theme = inquirer.select(
        message="Choose color theme:",
        choices=choices,
        pointer="👉"
    ).execute()
    
    # Apply theme change if different from current
    if new_theme != get_current_theme():
        set_theme(new_theme)
        console.print(f"[{get_color('success')}]✓[/{get_color('success')}] Theme changed to: {new_theme.title()}")
        
        # Demonstrate immediate effect with new banner
        console.print("\n[bold]Theme applied! Here's your new banner:[/bold]")
        show_banner()
    else:
        console.print(f"[{get_color('warning')}]Theme '{new_theme.title()}' is already active[/{get_color('warning')}]")
    
    return new_theme