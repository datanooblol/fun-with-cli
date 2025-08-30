"""File operations module for CRUD functionality."""

import os
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from prompt_toolkit import prompt
from prompt_toolkit.formatted_text import HTML
from .config import get_color
from .vim_editor import create_vim_bindings, create_normal_bindings

console = Console()

def create_file():
    """Create a new file using real-time multi-line editor."""
    try:
        # Get filename from user with validation
        filename = inquirer.text(
            message="Enter filename (ESC to cancel):",
            validate=lambda x: len(x.strip()) > 0
        ).execute()
        
        # Ask user for editor preference
        editor_choice = inquirer.select(
            message="Choose editor mode:",
            choices=[
                Choice("vim", "💻 Vim-like editor (recommended)"),
                Choice("normal", "✏️  Normal editor")
            ]
        ).execute()
        
        if editor_choice == "vim":
            console.print("[dim]Vim mode: Press F1 for help, Ctrl+D to save[/dim]")
            bindings = create_vim_bindings()
            content = prompt(
                HTML('<b>Vim Editor:</b>\n'),
                multiline=True,
                vi_mode=True,
                key_bindings=bindings
            )
        else:
            console.print("[dim]Normal editor: Tab for indent, Shift+Tab for unindent, Ctrl+D to save[/dim]")
            bindings = create_normal_bindings()
            content = prompt(
                HTML('<b>Enter file content:</b>\n'),
                multiline=True,
                key_bindings=bindings
            )
        
        # Create parent directories if they don't exist
        parent_dir = os.path.dirname(filename)
        if parent_dir and not os.path.exists(parent_dir):
            os.makedirs(parent_dir, exist_ok=True)
            console.print(f"[{get_color('success')}]Created directory: {parent_dir}[/{get_color('success')}]")
        
        # Write content to file
        with open(filename, 'w') as f:
            f.write(content)
            
        console.print(f"[{get_color('success')}]✓[/{get_color('success')}] File '{filename}' created successfully!")
        
    except (KeyboardInterrupt, EOFError):
        console.print(f"[{get_color('warning')}]File creation cancelled[/{get_color('warning')}]")
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error creating file: {e}")

def read_file():
    """Read and display file content in a formatted panel."""
    try:
        filename = inquirer.text(
            message="Enter filename to read (ESC to cancel):",
            validate=lambda x: len(x.strip()) > 0
        ).execute()
        
        with open(filename, 'r') as f:
            content = f.read()
        
        if content.strip():
            console.print(Panel(
                content, 
                title=f"📄 {filename}",
                border_style=get_color("border")
            ))
        else:
            console.print(f"[{get_color('warning')}]File '{filename}' is empty[/{get_color('warning')}]")
            
    except KeyboardInterrupt:
        console.print(f"[{get_color('warning')}]Read cancelled[/{get_color('warning')}]")
    except FileNotFoundError:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] File '{filename}' not found")
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error reading file: {e}")

def update_file():
    """Update existing file with multiple editing modes."""
    try:
        filename = inquirer.text(
            message="Enter filename to update (ESC to cancel):",
            validate=lambda x: len(x.strip()) > 0
        ).execute()
    except KeyboardInterrupt:
        console.print(f"[{get_color('warning')}]Update cancelled[/{get_color('warning')}]")
        return
    
    if not os.path.exists(filename):
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] File '{filename}' not found")
        return
    
    # Show current content with line numbers
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        numbered_content = ""
        for i, line in enumerate(lines, 1):
            numbered_content += f"{i:3}: {line.rstrip()}\n"
        
        console.print(Panel(
            numbered_content, 
            title=f"Current content of {filename}", 
            border_style=get_color("warning")
        ))
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error reading current content: {e}")
        return
    
    # Get editing mode choice
    try:
        action = inquirer.select(
            message="How do you want to update? (ESC to cancel)",
            choices=[
                Choice("edit_vim", "💻 Vim-like editor"),
                Choice("edit_realtime", "✏️  Real-time editor (full file)"),
                Choice("edit_line", "📝 Edit specific line"),
                Choice("replace", "🔄 Replace all content"),
                Choice("append", "➕ Append to end")
            ]
        ).execute()
    except KeyboardInterrupt:
        console.print(f"[{get_color('warning')}]Update cancelled[/{get_color('warning')}]")
        return
    
    # Execute selected editing mode
    try:
        current_text = ''.join(lines)
        
        if action == "edit_vim":
            console.print("[bold]Vim-like editor mode[/bold]")
            console.print("[dim]Press F1 for help, Ctrl+D to save[/dim]")
            
            bindings = create_vim_bindings()
            new_content = prompt(
                HTML('<b>Vim Editor:</b>\n'),
                default=current_text,
                multiline=True,
                vi_mode=True,
                key_bindings=bindings
            )
            
            with open(filename, 'w') as f:
                f.write(new_content)
                
        elif action == "edit_realtime":
            console.print("[bold]Real-time editor mode[/bold]")
            console.print("[dim]Tab for indent, Shift+Tab for unindent, Ctrl+D to save[/dim]")
            
            bindings = create_normal_bindings()
            new_content = prompt(
                HTML('<b>Edit file:</b>\n'),
                default=current_text,
                multiline=True,
                key_bindings=bindings
            )
            
            with open(filename, 'w') as f:
                f.write(new_content)
                
        elif action == "edit_line":
            line_num = inquirer.text(
                message=f"Enter line number to edit (1-{len(lines)}):",
                validate=lambda x: x.isdigit() and 1 <= int(x) <= len(lines)
            ).execute()
            line_idx = int(line_num) - 1
            
            console.print(f"Editing line {line_num}: {lines[line_idx].rstrip()}")
            console.print("[dim]Vim mode enabled. Press F1 for help[/dim]")
            
            bindings = create_vim_bindings()
            new_line = prompt(
                HTML('<b>Edit line:</b> '),
                default=lines[line_idx].rstrip(),
                vi_mode=True,
                key_bindings=bindings
            )
            
            lines[line_idx] = new_line + "\n"
            with open(filename, 'w') as f:
                f.writelines(lines)
                
        elif action == "replace":
            console.print("[dim]Multi-line editor. Ctrl+D to save, Ctrl+C to cancel[/dim]")
            bindings = create_normal_bindings()
            new_content = prompt(
                HTML('<b>Enter new content:</b>\n'),
                multiline=True,
                key_bindings=bindings
            )
            with open(filename, 'w') as f:
                f.write(new_content)
                
        elif action == "append":
            console.print("[dim]Multi-line editor. Ctrl+D to save, Ctrl+C to cancel[/dim]")
            bindings = create_normal_bindings()
            new_content = prompt(
                HTML('<b>Enter content to append:</b>\n'),
                multiline=True,
                key_bindings=bindings
            )
            with open(filename, 'a') as f:
                f.write("\n" + new_content)
        
        console.print(f"[{get_color('success')}]✓[/{get_color('success')}] File '{filename}' updated successfully!")
        
    except (KeyboardInterrupt, EOFError):
        console.print(f"[{get_color('warning')}]Update cancelled[/{get_color('warning')}]")
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error updating file: {e}")

def delete_file():
    """Delete a file with confirmation prompt."""
    try:
        filename = inquirer.text(
            message="Enter filename to delete (ESC to cancel):",
            validate=lambda x: len(x.strip()) > 0
        ).execute()
        
        if not os.path.exists(filename):
            console.print(f"[{get_color('error')}]✗[/{get_color('error')}] File '{filename}' not found")
            return
        
        confirm = inquirer.confirm(
            message=f"Are you sure you want to delete '{filename}'?",
            default=False
        ).execute()
        
        if confirm:
            os.remove(filename)
            console.print(f"[{get_color('success')}]✓[/{get_color('success')}] File '{filename}' deleted successfully!")
        else:
            console.print(f"[{get_color('warning')}]Delete cancelled[/{get_color('warning')}]")
            
    except KeyboardInterrupt:
        console.print(f"[{get_color('warning')}]Delete cancelled[/{get_color('warning')}]")
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error deleting file: {e}")

def list_files():
    """List all files in current directory with details."""
    try:
        files = [f for f in os.listdir('.') if os.path.isfile(f)]
        
        if not files:
            console.print(f"[{get_color('warning')}]No files found in current directory[/{get_color('warning')}]")
            return
        
        table = Table(title="📁 Files in Current Directory")
        table.add_column("Filename", style=get_color("secondary"))
        table.add_column("Size", style=get_color("success"))
        table.add_column("Modified", style=get_color("warning"))
        
        for file in sorted(files):
            size = os.path.getsize(file)
            mtime = os.path.getmtime(file)
            mod_time = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
            size_str = f"{size} bytes" if size < 1024 else f"{size/1024:.1f} KB"
            table.add_row(file, size_str, mod_time)
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[{get_color('error')}]✗[/{get_color('error')}] Error listing files: {e}")