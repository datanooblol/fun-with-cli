"""Vim-like editor module with key bindings and help system."""

from rich.console import Console
from rich.panel import Panel
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.keys import Keys
from .config import get_color

console = Console()

def show_vim_help():
    """Display vim key bindings help in a formatted panel."""
    help_text = """VIM KEY BINDINGS:

📍 NAVIGATION:
  h, j, k, l    - Left, Down, Up, Right
  w, b          - Next word, Previous word
  0, $          - Start of line, End of line
  gg, G         - First line, Last line
  Ctrl+f, Ctrl+b - Page down, Page up

✏️  EDITING:
  i             - Insert mode (before cursor)
  a             - Insert mode (after cursor)
  o             - New line below and insert
  O             - New line above and insert
  x             - Delete character
  dd            - Delete line
  yy            - Copy line
  p             - Paste
  u             - Undo
  Ctrl+r        - Redo

🔍 SEARCH:
  /text         - Search forward
  ?text         - Search backward
  n             - Next match
  N             - Previous match

💾 COMMANDS:
  :w            - Save file
  :q            - Quit
  :wq           - Save and quit
  :help         - Show this help
  F1            - Show this help

🎯 MODES:
  ESC           - Normal mode
  i, a, o       - Insert mode
  v             - Visual mode

Press any key to continue..."""
    
    console.print(Panel(
        help_text,
        title="📚 Vim Editor Help",
        border_style=get_color("primary")
    ))
    
    # Wait for user input
    input()

def create_vim_bindings():
    """Create custom vim-like key bindings for the editor.
    
    Returns:
        KeyBindings: Configured key bindings object
    """
    bindings = KeyBindings()
    
    # Help system
    @bindings.add(Keys.F1)
    def show_help(event):
        """Show vim help when F1 is pressed."""
        show_vim_help()
    
    # Tab indentation (works in insert mode)
    @bindings.add(Keys.Tab)
    def tab_indent(event):
        """Insert 4 spaces for indentation."""
        event.current_buffer.insert_text('    ')
    
    @bindings.add('s-tab')
    def shift_tab_unindent(event):
        """Remove up to 4 spaces for unindentation."""
        buffer = event.current_buffer
        line_start = buffer.document.get_start_of_line_position()
        line_text = buffer.document.current_line
        
        spaces_to_remove = 0
        for char in line_text[:4]:
            if char == ' ':
                spaces_to_remove += 1
            else:
                break
        
        if spaces_to_remove > 0:
            buffer.cursor_position += line_start
            buffer.delete(spaces_to_remove)
    
    return bindings

def create_normal_bindings():
    """Create normal editor key bindings.
    
    Returns:
        KeyBindings: Configured key bindings object
    """
    bindings = KeyBindings()
    
    @bindings.add(Keys.Tab)
    def _(event):
        event.current_buffer.insert_text('    ')
    
    @bindings.add('s-tab')
    def _(event):
        buffer = event.current_buffer
        line_start = buffer.document.get_start_of_line_position()
        line_text = buffer.document.current_line
        
        spaces_to_remove = 0
        for char in line_text[:4]:
            if char == ' ':
                spaces_to_remove += 1
            else:
                break
        
        if spaces_to_remove > 0:
            buffer.cursor_position += line_start
            buffer.delete(spaces_to_remove)
    
    return bindings