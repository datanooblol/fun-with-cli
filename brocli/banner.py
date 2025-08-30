"""Banner display module for BRO-CLI."""

import pyfiglet
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from .config import get_color

console = Console()

def show_banner():
    """Display BRO-CLI ASCII banner with themed colors.
    
    Creates an ASCII art banner using pyfiglet and displays it in a
    colored panel using the current theme's primary and secondary colors.
    """
    # Generate ASCII art text using pyfiglet with slant font
    banner = pyfiglet.figlet_format("BRO-CLI", font="slant")
    # Create rich Text object with primary theme color
    banner_text = Text(banner, style=get_color("primary"))
    # Display banner in a panel with secondary color border
    console.print(Panel(banner_text, border_style=get_color("secondary")))