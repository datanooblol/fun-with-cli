# BRO-CLI

Interactive CLI application with file operations, real-time editing, and dynamic theming.

## Features

- **ASCII Banner** - Stylized BRO-CLI logo on startup
- **File CRUD Operations** - Create, Read, Update, Delete files
- **Real-time Editing** - Multi-line editor with Tab/Shift+Tab indentation
- **Dynamic Themes** - Blue, Green, Purple color schemes with instant preview
- **Arrow Key Navigation** - Intuitive menu navigation
- **Auto Directory Creation** - Creates parent directories when needed

## Installation

```bash
# Install dependencies
pip install rich InquirerPy pyfiglet prompt-toolkit

# Or with uv
uv add rich InquirerPy pyfiglet prompt-toolkit
```

## Usage

### Start the CLI
```bash
# Run directly
python -m brocli.cli

# Or if installed as package
brocli
```

### Expected Results

#### 1. Startup Banner
```
┌─────────────────────────────────────┐
│    ____  ____  ____        ________  │
│   / __ )/ __ \/ __ \      / ____/ /  │
│  / __  / /_/ / / / /_____/ /   / /   │
│ / /_/ / _, _/ /_/ /_____/ /___/ /___  │
│/_____/_/ |_|\____/      \____/_____/ │
└─────────────────────────────────────┘
```

#### 2. Main Menu
```
? Select an option:
👉 📁 File Operations
   🔧 Settings  
   ❌ Exit
```

#### 3. File Operations Menu
```
? File Operations:
👉 📝 Create File
   👀 Read File
   ✏️  Update File
   🗑️  Delete File
   📋 List Files
   ⬅️  Back to Main Menu
```

#### 4. Create File Example
```bash
? Enter filename (ESC to cancel): test/example.py
✓ Created directory: test
Real-time editor. Ctrl+D to save, Ctrl+C to cancel
Enter file content:
# Python example
def hello():
    print("Hello World!")
    
if __name__ == "__main__":
    hello()

✓ File 'test/example.py' created successfully!
```

#### 5. Read File Example
```bash
? Enter filename to read (ESC to cancel): test/example.py

┌─ 📄 test/example.py ─┐
│ # Python example     │
│ def hello():         │
│     print("Hello!")  │
│                      │
│ if __name__ == "__main__": │
│     hello()          │
└──────────────────────┘
```

#### 6. Update File Options
```bash
? Enter filename to update (ESC to cancel): test/example.py

┌─ Current content of test/example.py ─┐
│   1: # Python example               │
│   2: def hello():                   │
│   3:     print("Hello World!")      │
│   4:                                │
│   5: if __name__ == "__main__":      │
│   6:     hello()                    │
└─────────────────────────────────────┘

? How do you want to update? (ESC to cancel)
👉 ✏️  Real-time editor (full file)
   📝 Edit specific line
   🔄 Replace all content
   ➕ Append to end
```

#### 7. List Files Example
```bash
┌─ 📁 Files in Current Directory ─┐
│ Filename     │ Size    │ Modified     │
│ example.py   │ 156 bytes │ 2024-01-15 14:30 │
│ README.md    │ 2.1 KB  │ 2024-01-15 12:45 │
│ cli.py       │ 15.3 KB │ 2024-01-15 16:20 │
└──────────────────────────────────┘
```

#### 8. Theme Selection
```bash
? Choose color theme:
   🔵 Blue (Current)
👉 🟢 Green
   🟣 Purple

✓ Theme changed to: Green

Theme applied! Here's your new banner:
[Green-colored ASCII banner displays]
```

## Editor Controls

### Real-time Editor
- **Tab** - Insert 4 spaces (indentation)
- **Shift+Tab** - Remove up to 4 spaces (unindent)
- **Ctrl+D** - Save and exit
- **Ctrl+C** - Cancel editing
- **ESC** - Cancel prompts

### Navigation
- **↑/↓** - Navigate menu options
- **Enter** - Select option
- **ESC** - Cancel/go back
- **Ctrl+C** - Exit application

## File Operations

| Operation | Description | Features |
|-----------|-------------|----------|
| **Create** | New file with content | Auto-directory creation, real-time editor |
| **Read** | Display file contents | Formatted panel, empty file detection |
| **Update** | Edit existing files | 4 modes: full edit, line edit, replace, append |
| **Delete** | Remove files | Confirmation prompt, safety checks |
| **List** | Show directory contents | File size, modification date, sorted display |

## Themes

| Theme | Primary | Secondary | Use Case |
|-------|---------|-----------|----------|
| **Blue** | Bold Blue | Cyan | Professional, default |
| **Green** | Bold Green | Bright Green | Nature-inspired |
| **Purple** | Bold Magenta | Bright Magenta | Creative, artistic |

## Technical Stack

| Feature | Library | Purpose |
|---------|---------|----------|
| CLI Framework | InquirerPy | Menu navigation, prompts |
| Text Styling | rich | Colors, panels, tables |
| ASCII Art | pyfiglet | Banner generation |
| Real-time Editing | prompt_toolkit | Advanced text input |
| File Operations | os, pathlib | File system interaction |
