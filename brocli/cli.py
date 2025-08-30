#!/usr/bin/env python3
"""BRO-CLI: Main application entry point.

Modular CLI application with:
- ASCII banner display
- File CRUD operations with real-time editing
- Dynamic color theming
- Arrow key navigation
- Multi-select capabilities
"""

import sys
from rich.console import Console
from .banner import show_banner
from .menus import main_menu, file_operations_menu
from .file_operations import create_file, read_file, update_file, delete_file, list_files
from .system_tools import system_tools_menu
from .settings import settings_menu
from .vim_editor import show_vim_help
from .config import get_color

console = Console()















def run_cli():
    """Main CLI application loop with menu navigation and error handling.
    
    Displays banner, handles menu navigation, and processes user choices.
    Includes graceful error handling and exit procedures.
    """
    # Display welcome banner on startup
    show_banner()
    
    # Main application loop
    while True:
        try:
            # Display main menu and get user choice
            choice = main_menu()
            
            # Handle exit command
            if choice == "exit":
                console.print(f"[{get_color('warning')}]👋 Goodbye![/{get_color('warning')}]")
                sys.exit(0)  # Exit with success code
                
            # Handle file operations menu
            elif choice == "file_ops":
                # Get file operation choice
                file_choice = file_operations_menu()
                
                # Route to appropriate file operation function
                if file_choice == "create":
                    create_file()  # Create new file
                elif file_choice == "read":
                    read_file()    # Read and display file
                elif file_choice == "update":
                    update_file()  # Edit existing file
                elif file_choice == "delete":
                    delete_file()  # Delete file
                elif file_choice == "list":
                    list_files()   # List directory contents
                elif file_choice == "vim_help":
                    show_vim_help()  # Show vim key bindings help
                # "back" choice returns to main menu automatically
                    
            # Handle system tools menu (multi-select demo)
            elif choice == "system_tools":
                system_tools_menu()  # Multi-select functionality demo
                
            # Handle settings menu
            elif choice == "settings":
                settings_menu()  # Change theme settings
                
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            console.print(f"\n[{get_color('warning')}]👋 Goodbye![/{get_color('warning')}]")
            sys.exit(0)  # Exit cleanly

# Entry point - only run if script is executed directly
if __name__ == "__main__":
    run_cli()  # Start the CLI application