# 📦 DupSnap Installation Guide

Complete guide to installing DupSnap as a global command-line tool.

---

## 🚀 Quick Install (Recommended)

### Method 1: Install from Source (Local)

1. **Download/Extract the DupSnap folder**

2. **Navigate to the folder:**
   ```bash
   cd path/to/dupsnap
   ```

3. **Install:**
   ```bash
   pip install .
   ```

4. **Done! Now use it anywhere:**
   ```bash
   dupsnap folder1 folder2 -o duplicates
   ```

---

## 📋 Installation Methods

### Method 2: Editable Install (For Development)

Install in "development mode" so changes to the code take effect immediately:

```bash
pip install -e .
```

### Method 3: Install with User Flag (No Admin Required)

If you don't have admin/sudo permissions:

```bash
pip install --user .
```

Then add Python's user scripts directory to your PATH:

**Windows:**
- The scripts are installed to: `%APPDATA%\Python\Python3X\Scripts`
- Add this to your PATH environment variable

**Linux/Mac:**
```bash
export PATH="$HOME/.local/bin:$PATH"
# Add this line to your ~/.bashrc or ~/.zshrc to make it permanent
```

---

## ✅ Verify Installation

```bash
# Check if dupsnap is installed
dupsnap --version

# Should output:
# DupSnap v1.0 - Duplicate Image Finder

# Get help
dupsnap --help
```

---

## 🔧 Uninstall

```bash
pip uninstall dupsnap
```

---

## 📁 Project Structure

After installation, your folder should look like this:

```
dupsnap/
├── dupsnap/
│   ├── __init__.py
│   └── cli.py          # Main application code
├── setup.py            # Installation configuration
├── requirements.txt    # Dependencies
├── README.md          # Documentation
├── INSTALL.md         # This file
├── LICENSE            # MIT License
└── MANIFEST.in        # Package manifest
```

---

## 🐛 Troubleshooting

### "dupsnap: command not found"

**Solution 1:** Reinstall with user flag:
```bash
pip uninstall dupsnap
pip install --user .
```

**Solution 2:** Check if Scripts folder is in PATH:

**Windows:**
```cmd
echo %PATH%
```
Look for: `C:\Users\YourName\AppData\Local\Programs\Python\Python3X\Scripts`

**Linux/Mac:**
```bash
echo $PATH
```
Look for: `/home/yourname/.local/bin` or `/usr/local/bin`

**Solution 3:** Add to PATH manually:

**Windows:**
1. Search "Environment Variables" in Start Menu
2. Edit "Path" variable
3. Add: `C:\Users\YourName\AppData\Local\Programs\Python\Python3X\Scripts`

**Linux/Mac:**
```bash
# Add to ~/.bashrc or ~/.zshrc
export PATH="$HOME/.local/bin:$PATH"

# Then reload
source ~/.bashrc
```

### "Permission denied" error

**Windows:**
Run Command Prompt as Administrator

**Linux/Mac:**
```bash
sudo pip install .
# OR
pip install --user .
```

### "No module named 'Pillow'" after installation

Dependencies weren't installed. Reinstall:
```bash
pip install --force-reinstall .
```

### Want to install globally but getting permission errors?

Use virtual environment (recommended):
```bash
# Create virtual environment
python -m venv dupsnap-env

# Activate it
# Windows:
dupsnap-env\Scripts\activate
# Linux/Mac:
source dupsnap-env/bin/activate

# Install
pip install .

# Now 'dupsnap' command works in this environment
```

---

## 🔄 Updating DupSnap

If you make changes to the code or download a new version:

```bash
# Navigate to dupsnap folder
cd path/to/dupsnap

# Reinstall
pip install --upgrade .

# Or for editable install:
pip install --upgrade -e .
```

---

## 📦 Building Distribution Packages (Advanced)

If you want to share DupSnap with others:

```bash
# Install build tools
pip install build twine

# Build distribution packages
python -m build

# This creates:
# dist/dupsnap-1.0.0.tar.gz
# dist/dupsnap-1.0.0-py3-none-any.whl

# Others can then install with:
pip install dupsnap-1.0.0-py3-none-any.whl
```

---

## 🌐 Platform-Specific Notes

### Windows
- Use Command Prompt or PowerShell
- May need to run as Administrator
- Scripts installed to: `Python3X\Scripts\`

### macOS
- Use Terminal
- May need `sudo` for global install
- Scripts installed to: `/usr/local/bin/` or `~/.local/bin/`

### Linux
- Use Terminal
- May need `sudo` for global install
- Scripts installed to: `/usr/local/bin/` or `~/.local/bin/`

---

## ✨ Success! Now What?

After successful installation, you can use DupSnap from anywhere:

```bash
# Navigate to your photos
cd ~/Pictures

# Run DupSnap
dupsnap ./2023 ./2024 -o duplicates

# Or from any location
dupsnap "C:\Photos\Vacation" "D:\Backup" -o "C:\Duplicates"
```

No need to type `python dupsnap.py` anymore! 🎉

---

## 💡 Pro Tips

1. **Create an alias (optional):**
   ```bash
   # Linux/Mac: Add to ~/.bashrc
   alias ds='dupsnap'
   
   # Now you can use:
   ds folder1 folder2
   ```

2. **Add to startup script:**
   Create a batch/shell script for regular cleanup:
   ```bash
   #!/bin/bash
   dupsnap ~/Downloads ~/Pictures -o ~/Trash/image-duplicates -t 5
   ```

3. **Check installation location:**
   ```bash
   which dupsnap     # Linux/Mac
   where dupsnap     # Windows
   ```

---

Need help? Check the main README.md for usage examples!
