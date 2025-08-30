"""System tools module with multi-select capabilities."""

import time
import random
from rich.console import Console
from rich.panel import Panel
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from .config import get_color

console = Console()

def system_tools_menu():
    """System tools menu with multi-select capabilities (mock demo)."""
    console.print("[bold]System Tools - Multi-Select Demo[/bold]")
    console.print("[dim]Use Space to toggle, Enter to confirm selection[/dim]")
    
    # Define available system tools with descriptions
    choices = [
        Choice("process", "🔄 Process Monitor - Show running processes"),
        Choice("disk", "💾 Disk Usage - Check disk space"),
        Choice("network", "🌐 Network Info - Display network status"),
        Choice("memory", "🧠 Memory Usage - Show RAM statistics"),
        Choice("cpu", "📊 CPU Monitor - Display CPU usage"),
        Choice("logs", "📄 System Logs - View recent log entries")
    ]
    
    try:
        # Multi-select checkbox interface
        selected_tools = inquirer.checkbox(
            message="Select tools to run (Space to toggle, Enter to confirm):",
            choices=choices,
            pointer="👉",
            instruction="(Use arrow keys to navigate, Space to select/deselect)"
        ).execute()
        
        # Process selected tools
        if selected_tools:
            console.print(f"\n[{get_color('success')}]✓[/{get_color('success')}] Running {len(selected_tools)} selected tools...")
            
            # Mock execution of each selected tool
            for tool in selected_tools:
                run_mock_tool(tool)
                
            console.print(f"\n[{get_color('success')}]✓[/{get_color('success')}] All selected tools completed successfully!")
        else:
            console.print(f"[{get_color('warning')}]No tools selected[/{get_color('warning')}]")
            
    except KeyboardInterrupt:
        console.print(f"[{get_color('warning')}]Tool selection cancelled[/{get_color('warning')}]")

def run_mock_tool(tool_name):
    """Execute mock functionality for selected system tool.
    
    Args:
        tool_name (str): Name of the tool to run
    """
    # Tool configurations with mock data
    tools_config = {
        "process": {
            "name": "Process Monitor",
            "emoji": "🔄",
            "data": ["python.exe (PID: 1234)", "chrome.exe (PID: 5678)", "code.exe (PID: 9012)"]
        },
        "disk": {
            "name": "Disk Usage",
            "emoji": "💾",
            "data": ["C:\\ - 45.2 GB free of 250 GB", "D:\\ - 128.7 GB free of 500 GB"]
        },
        "network": {
            "name": "Network Info",
            "emoji": "🌐",
            "data": ["WiFi: Connected (192.168.1.100)", "Ethernet: Disconnected", "VPN: Active"]
        },
        "memory": {
            "name": "Memory Usage",
            "emoji": "🧠",
            "data": ["Total RAM: 16 GB", "Used: 8.2 GB (51%)", "Available: 7.8 GB"]
        },
        "cpu": {
            "name": "CPU Monitor",
            "emoji": "📊",
            "data": ["CPU Usage: 23%", "Temperature: 45°C", "Cores: 8 (16 threads)"]
        },
        "logs": {
            "name": "System Logs",
            "emoji": "📄",
            "data": ["[INFO] System startup completed", "[WARN] Low disk space on C:\\", "[INFO] Network connected"]
        }
    }
    
    if tool_name in tools_config:
        tool = tools_config[tool_name]
        
        # Show tool execution with loading effect
        console.print(f"\n{tool['emoji']} Running {tool['name']}...")
        
        # Simulate processing time
        time.sleep(random.uniform(0.5, 1.5))
        
        # Display mock results in a panel
        result_text = "\n".join(tool['data'])
        console.print(Panel(
            result_text,
            title=f"{tool['emoji']} {tool['name']} Results",
            border_style=get_color("secondary")
        ))
    else:
        console.print(f"[{get_color('error')}]Unknown tool: {tool_name}[/{get_color('error')}]")