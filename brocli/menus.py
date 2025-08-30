"""Menu navigation module for BRO-CLI."""

from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from .vim_editor import show_vim_help

def main_menu():
    """Display main menu with arrow key navigation.
    
    Returns:
        str: Selected menu option key (file_ops, system_tools, settings, exit)
    """
    choices = [
        Choice("file_ops", "📁 File Operations"),
        Choice("system_tools", "⚙️  System Tools"),
        Choice("settings", "🔧 Settings"),
        Choice("exit", "❌ Exit")
    ]
    
    result = inquirer.select(
        message="Select an option:",
        choices=choices,
        pointer="👉"
    ).execute()
    
    return result

def file_operations_menu():
    """Display file operations submenu with CRUD options.
    
    Returns:
        str: Selected file operation (create, read, update, delete, list, vim_help, back)
    """
    choices = [
        Choice("create", "📝 Create File"),
        Choice("read", "👀 Read File"),
        Choice("update", "✏️  Update File"),
        Choice("delete", "🗑️  Delete File"),
        Choice("list", "📋 List Files"),
        Choice("vim_help", "📚 Vim Help"),
        Choice("back", "⬅️  Back to Main Menu")
    ]
    
    result = inquirer.select(
        message="File Operations:",
        choices=choices,
        pointer="👉"
    ).execute()
    
    return result