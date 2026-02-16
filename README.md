# 📸 DupSnap

```
 ____              ____                    
|  _ \ _   _ _ __ / ___| _ __   __ _ _ __  
| | | | | | | '_ \\___ \| '_ \ / _` | '_ \ 
| |_| | |_| | |_) |___) | | | | (_| | |_) |
|____/ \__,_| .__/|____/|_| |_|\__,_| .__/ 
            |_|                     |_|    
```

**Snap away your duplicate images** 📸

A powerful Python command-line tool that detects and manages duplicate images across multiple folders using both exact file matching and perceptual hashing for visual similarity.

**DupSnap** helps you clean up messy photo collections by finding exact copies and visually similar images, keeping your folders organized and storage efficient.

## ✨ Features

- **Dual Detection Methods:**
  - Exact duplicates (via MD5 hashing)
  - Visual similarity (via perceptual hashing)
- **Command-Line Interface:** Easy to use from terminal
- **Safe Operations:** Moves duplicates instead of deleting
- **Conflict Prevention:** Automatic filename conflict resolution
- **Recursive Scanning:** Processes nested folder structures
- **Progress Tracking:** Real-time progress updates
- **Configurable Similarity:** Adjustable threshold for visual matching
- **Comprehensive Stats:** Detailed summary report

## 🚀 Installation

### Quick Install

```bash
# Navigate to the dupsnap folder
cd path/to/dupsnap

# Install DupSnap
pip install .

# Done! Now use it anywhere
dupsnap folder1 folder2 -o duplicates
```

### Alternative: Install without Admin (User Install)

```bash
pip install --user .
```

### For Development (Editable Install)

```bash
pip install -e .
```

### Verify Installation

```bash
dupsnap --version
# Should output: DupSnap v1.0 - Duplicate Image Finder
```

📖 **For detailed installation instructions and troubleshooting, see [INSTALL.md](INSTALL.md)**

---

## 📋 Requirements

- Python 3.7 or higher
- Windows, macOS, or Linux

## 🎯 Usage (After Installation)

### Basic Usage
```bash
# Scan 3 folders for duplicates
dupsnap "C:\Pictures\Folder1" "C:\Pictures\Folder2" "C:\Pictures\Folder3"

# Or use relative paths
dupsnap ./folder1 ./folder2 ./folder3

# Scan current directory
dupsnap .
```

### Custom Duplicates Folder
```bash
# Specify where to move duplicates
dupsnap folder1 folder2 -o my_duplicates

dupsnap folder1 folder2 --output "D:\Backup\Duplicates"
```

### Adjust Similarity Threshold
```bash
# Strict matching (threshold = 3)
dupsnap folder1 folder2 -t 3

# Relaxed matching (threshold = 10)
dupsnap folder1 folder2 --threshold 10
```

### Combined Options
```bash
dupsnap "C:\Photos\2023" "C:\Photos\2024" "D:\Backup" -o "C:\Duplicates" -t 5
```

## 📖 Command-Line Options

```
positional arguments:
  folders               One or more folders to scan for duplicate images

optional arguments:
  -h, --help            Show help message and exit
  -o, --output FOLDER   Folder where duplicates will be moved (default: duplicates)
  -t, --threshold 0-64  Similarity threshold (default: 5)
  -v, --version         Show version number

Similarity Threshold Guide:
  0  = Only exact visual matches
  5  = Very similar (recommended, default)
  10 = Moderately similar
  15 = Loosely similar (may have false positives)
```

## 📋 Examples

### Example 1: Basic Scan
```bash
dupsnap "C:\Users\John\Pictures\Vacation" "C:\Users\John\Downloads"
```

**Output:**
```
============================================================
⚙️  CONFIGURATION
============================================================
Source folders (2):
  1. C:\Users\John\Pictures\Vacation
  2. C:\Users\John\Downloads

Duplicates folder: C:\Users\John\duplicates
Similarity threshold: 5
============================================================

▶️  Proceed with scanning? (y/n): y

============================================================
📸 DUPSNAP - DUPLICATE IMAGE FINDER
============================================================
Similarity threshold: 5 (0=exact, 5=very similar)
Duplicates will be moved to: C:\Users\John\duplicates

📊 Found 347 images to process

Progress: 347/347 (100%)
...
```

### Example 2: Custom Output and Threshold
```bash
dupsnap ./photos ./backup -o ./removed_duplicates -t 10
```

### Example 3: Windows Paths with Spaces
```bash
dupsnap "C:\My Photos\2024" "C:\My Photos\2023" -o "C:\Trash\Duplicates"
```

### Example 4: Get Help
```bash
dupsnap --help
```

## 🔒 Safety Features

- **Confirmation Prompt:** Asks for confirmation before scanning
- **No Deletion:** Files are moved, not deleted
- **Conflict Resolution:** Automatic renaming prevents overwrites
- **Error Handling:** Robust error management with detailed logging
- **Original Preservation:** First occurrence is always kept as original

## 📁 Supported Formats

- `.jpg`, `.jpeg`
- `.png`
- `.webp`
- `.bmp`
- `.gif`

## 💡 Tips for Best Results

1. **Start Small:** Test on a small folder first
2. **Use Default Threshold:** `threshold=5` works for most cases
3. **Review Before Deleting:** Check the duplicates folder before permanent deletion
4. **Use Absolute Paths:** For clarity, especially on Windows
5. **Quote Paths with Spaces:** `"C:\My Folder"` not `C:\My Folder`

## 🛠️ Advanced Usage

### Batch Processing with Different Thresholds
```bash
# Strict pass
dupsnap folder1 folder2 -t 3 -o duplicates_strict

# Normal pass
dupsnap folder1 folder2 -t 5 -o duplicates_normal

# Relaxed pass
dupsnap folder1 folder2 -t 10 -o duplicates_relaxed
```

### Scripting (Windows Batch File)
Create `find_duplicates.bat`:
```batch
@echo off
dupsnap "C:\Photos\2023" "C:\Photos\2024" -o "C:\Duplicates" -t 5
pause
```

### Scripting (Linux/Mac Shell Script)
Create `find_duplicates.sh`:
```bash
#!/bin/bash
dupsnap ~/Pictures/2023 ~/Pictures/2024 -o ~/Duplicates -t 5
```

## 🐛 Troubleshooting

### "dupsnap: command not found"
See the [INSTALL.md](INSTALL.md) guide for detailed troubleshooting

Quick fix:
```bash
pip install --user .
# Then add Python's Scripts folder to PATH
```

### "Module not found" Error
```bash
pip install --upgrade Pillow imagehash
# Or reinstall DupSnap
pip install --force-reinstall .
```

### Permission Errors (Windows)
Run Command Prompt as Administrator, then:
```bash
pip install .
```

### Permission Errors (Linux/Mac)
```bash
# Option 1: User install (recommended)
pip install --user .

# Option 2: System install
sudo pip install .
```

### Path Issues on Windows
Use one of these formats:
```bash
# With quotes
dupsnap "C:\My Folder\Photos"

# Forward slashes
dupsnap "C:/My Folder/Photos"
```

## 📊 How It Works

1. **File Hash (Exact Duplicates):**
   - Calculates MD5 hash of entire file
   - Detects bit-for-bit identical files (even if renamed)

2. **Perceptual Hash (Visual Similarity):**
   - Creates a "fingerprint" of visual content
   - Compares using Hamming distance
   - Detects resized, compressed, or slightly modified images

3. **Processing Order:**
   - Scans folders in the order you specify
   - First occurrence = original (stays in place)
   - All subsequent duplicates = moved to duplicates folder

## ⚠️ Important Notes

- The script moves files, so ensure you have backups
- First occurrence of an image is kept as the "original"
- Filename conflicts are automatically resolved with suffixes
- Processing time depends on collection size and image resolution
- Use Ctrl+C to interrupt the process at any time

## 📝 Quick Reference

```bash
# Minimum command (uses defaults)
dupsnap folder1 folder2

# Full command with all options
dupsnap folder1 folder2 folder3 -o output_folder -t 5

# Show help
dupsnap -h

# Show version
dupsnap -v

# Uninstall
pip uninstall dupsnap
```

## 📝 License

Free to use and modify for personal and commercial projects.
