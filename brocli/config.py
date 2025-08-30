"""Configuration module for BRO-CLI themes and settings."""

# Global theme configuration dictionary
THEMES = {
    "blue": {  # Blue theme - default professional look
        "primary": "bold blue",      # Main accent color
        "secondary": "cyan",         # Secondary accent color
        "success": "bold green",     # Success messages
        "warning": "yellow",         # Warning messages
        "error": "bold red",         # Error messages
        "border": "blue"             # Panel borders
    },
    "green": {  # Green theme - nature-inspired
        "primary": "bold green",
        "secondary": "bright_green",
        "success": "bold cyan", 
        "warning": "yellow",
        "error": "bold red",
        "border": "green"
    },
    "purple": {  # Purple theme - creative look
        "primary": "bold magenta",
        "secondary": "bright_magenta",
        "success": "bold green",
        "warning": "yellow", 
        "error": "bold red",
        "border": "magenta"
    }
}

# Current active theme - can be changed at runtime
current_theme = "blue"

def get_color(color_type):
    """Get color code from current active theme.
    
    Args:
        color_type (str): Type of color needed (primary, secondary, success, warning, error, border)
        
    Returns:
        str: Rich color code for the requested color type
    """
    return THEMES[current_theme][color_type]

def set_theme(theme_name):
    """Set the current active theme.
    
    Args:
        theme_name (str): Name of theme to activate
    """
    global current_theme
    if theme_name in THEMES:
        current_theme = theme_name
        return True
    return False

def get_current_theme():
    """Get the current active theme name.
    
    Returns:
        str: Current theme name
    """
    return current_theme