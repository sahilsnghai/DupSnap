"""
DupSnap - Duplicate Image Finder
Detects and moves duplicate images across multiple folders using perceptual hashing.

A smart tool that finds exact and visually similar duplicate images.
"""

import os
import sys
import shutil
from pathlib import Path
from collections import defaultdict
from datetime import datetime
import hashlib
import argparse
from PIL import Image
import imagehash

class DuplicateImageFinder:
    def __init__(self, source_folders, duplicates_folder="duplicates", similarity_threshold=5):
        """
        Initialize the duplicate finder.
        
        Args:
            source_folders: List of folder paths to scan
            duplicates_folder: Where to move duplicates
            similarity_threshold: Hash difference threshold (0-64, lower = more strict)
                                0 = exact match only
                                5 = very similar (recommended)
                                10 = moderately similar
        """
        self.source_folders = [Path(f) for f in source_folders]
        self.duplicates_folder = Path(duplicates_folder)
        self.similarity_threshold = similarity_threshold
        
        # Supported image formats
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif'}
        
        # Statistics
        self.stats = {
            'total_scanned': 0,
            'duplicates_found': 0,
            'files_moved': 0,
            'errors': 0,
            'exact_duplicates': 0,
            'similar_duplicates': 0
        }
        
        # Storage for image hashes
        self.exact_hashes = {}  # MD5 hash -> file path
        self.perceptual_hashes = {}  # pHash -> file path
        
    def calculate_file_hash(self, filepath):
        """Calculate MD5 hash of file for exact duplicate detection."""
        try:
            hash_md5 = hashlib.md5()
            with open(filepath, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception as e:
            print(f"❌ Error hashing {filepath}: {e}")
            return None
    
    def calculate_perceptual_hash(self, filepath):
        """Calculate perceptual hash for visual similarity detection."""
        try:
            with Image.open(filepath) as img:
                # Convert to RGB if necessary
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                # Use average hash (faster) or phash (more accurate)
                return imagehash.phash(img)
        except Exception as e:
            print(f"❌ Error calculating perceptual hash for {filepath}: {e}")
            return None
    
    def find_similar_hash(self, phash):
        """Find if a similar perceptual hash exists."""
        for existing_hash, filepath in self.perceptual_hashes.items():
            # Calculate Hamming distance
            difference = phash - existing_hash
            if difference <= self.similarity_threshold:
                return filepath, difference
        return None, None
    
    def get_all_images(self):
        """Recursively find all image files in source folders."""
        all_images = []
        
        for folder in self.source_folders:
            if not folder.exists():
                print(f"⚠️  Warning: Folder not found: {folder}")
                continue
                
            print(f"📁 Scanning: {folder}")
            
            for filepath in folder.rglob('*'):
                if filepath.is_file() and filepath.suffix.lower() in self.supported_formats:
                    all_images.append(filepath)
        
        return all_images
    
    def create_unique_destination(self, original_path):
        """Create a unique destination path to avoid overwrite conflicts."""
        dest = self.duplicates_folder / original_path.name
        
        if not dest.exists():
            return dest
        
        # Add timestamp and counter if file exists
        stem = original_path.stem
        suffix = original_path.suffix
        counter = 1
        
        while dest.exists():
            new_name = f"{stem}_dup{counter}{suffix}"
            dest = self.duplicates_folder / new_name
            counter += 1
        
        return dest
    
    def move_duplicate(self, filepath, original_path, duplicate_type="exact"):
        """Safely move a duplicate file."""
        try:
            # Create duplicates folder if it doesn't exist
            self.duplicates_folder.mkdir(parents=True, exist_ok=True)
            
            # Get unique destination path
            dest = self.create_unique_destination(filepath)
            
            # Move the file
            shutil.move(str(filepath), str(dest))
            
            self.stats['files_moved'] += 1
            if duplicate_type == "exact":
                self.stats['exact_duplicates'] += 1
            else:
                self.stats['similar_duplicates'] += 1
            
            return True
            
        except Exception as e:
            print(f"❌ Error moving {filepath}: {e}")
            self.stats['errors'] += 1
            return False
    
    def process_images(self):
        """Main processing function."""
        print("\n" + "="*60)
        print("📸 DUPSNAP - DUPLICATE IMAGE FINDER")
        print("="*60)
        print(f"Similarity threshold: {self.similarity_threshold} (0=exact, 5=very similar)")
        print(f"Duplicates will be moved to: {self.duplicates_folder.absolute()}")
        print()
        
        # Get all images
        all_images = self.get_all_images()
        total_images = len(all_images)
        
        if total_images == 0:
            print("❌ No images found in the specified folders.")
            return
        
        print(f"📊 Found {total_images} images to process\n")
        
        # Process each image
        for idx, filepath in enumerate(all_images, 1):
            self.stats['total_scanned'] += 1
            
            # Progress indicator
            if idx % 10 == 0 or idx == total_images:
                print(f"Progress: {idx}/{total_images} ({idx*100//total_images}%)", end='\r')
            
            # Step 1: Check for exact duplicates using file hash
            file_hash = self.calculate_file_hash(filepath)
            if file_hash is None:
                self.stats['errors'] += 1
                continue
            
            if file_hash in self.exact_hashes:
                # Exact duplicate found
                original = self.exact_hashes[file_hash]
                print(f"\n🔁 Exact duplicate: {filepath.name}")
                print(f"   Original: {original}")
                self.stats['duplicates_found'] += 1
                self.move_duplicate(filepath, original, "exact")
                continue
            
            # Step 2: Check for visual similarity using perceptual hash
            phash = self.calculate_perceptual_hash(filepath)
            if phash is None:
                self.stats['errors'] += 1
                continue
            
            similar_file, difference = self.find_similar_hash(phash)
            
            if similar_file:
                # Similar image found
                print(f"\n🔍 Similar image: {filepath.name} (difference: {difference})")
                print(f"   Original: {similar_file}")
                self.stats['duplicates_found'] += 1
                self.move_duplicate(filepath, similar_file, "similar")
                continue
            
            # No duplicate found - register as original
            self.exact_hashes[file_hash] = filepath
            self.perceptual_hashes[phash] = filepath
        
        print("\n" + "="*60)
        self.print_summary()
    
    def print_summary(self):
        """Print final statistics."""
        print("\n📈 SUMMARY")
        print("="*60)
        print(f"✅ Total images scanned:     {self.stats['total_scanned']}")
        print(f"🔁 Total duplicates found:   {self.stats['duplicates_found']}")
        print(f"   - Exact duplicates:       {self.stats['exact_duplicates']}")
        print(f"   - Similar images:         {self.stats['similar_duplicates']}")
        print(f"📦 Files moved to duplicates: {self.stats['files_moved']}")
        print(f"⚠️  Errors encountered:      {self.stats['errors']}")
        print(f"\n📁 Duplicates folder: {self.duplicates_folder.absolute()}")
        print("="*60)


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        prog='dupsnap',
        description='DupSnap - Find and move duplicate images across multiple folders using perceptual hashing.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage with 3 folders
  python dupsnap.py folder1 folder2 folder3

  # Specify custom duplicates folder
  python dupsnap.py folder1 folder2 -o my_duplicates

  # Adjust similarity threshold
  python dupsnap.py folder1 folder2 -t 10

  # Use current directory as source
  python dupsnap.py .

Similarity Threshold Guide:
  0  = Only exact visual matches
  5  = Very similar (recommended, default)
  10 = Moderately similar
  15 = Loosely similar (may have false positives)
        """
    )
    
    parser.add_argument(
        'folders',
        nargs='+',
        help='One or more folders to scan for duplicate images'
    )
    
    parser.add_argument(
        '-o', '--output',
        dest='duplicates_folder',
        default='duplicates',
        help='Folder where duplicates will be moved (default: duplicates)'
    )
    
    parser.add_argument(
        '-t', '--threshold',
        dest='threshold',
        type=int,
        default=5,
        choices=range(0, 65),
        metavar='0-64',
        help='Similarity threshold: 0=exact, 5=very similar (default), 10=moderate, 15=loose'
    )
    
    parser.add_argument(
        '-v', '--version',
        action='version',
        version='DupSnap v1.0 - Duplicate Image Finder'
    )
    
    return parser.parse_args()


def main():
    """Main function with command-line interface."""
    
    # Parse command-line arguments
    args = parse_arguments()
    
    # Validate folders
    valid_folders = []
    for folder in args.folders:
        folder_path = Path(folder)
        if not folder_path.exists():
            print(f"⚠️  Warning: Folder does not exist: {folder}")
            response = input(f"   Continue anyway? (y/n): ").lower()
            if response != 'y':
                print("❌ Aborted.")
                sys.exit(1)
        valid_folders.append(folder)
    
    if not valid_folders:
        print("❌ No valid folders to process.")
        sys.exit(1)
    
    # Display configuration
    print("\n" + "="*60)
    print("⚙️  CONFIGURATION")
    print("="*60)
    print(f"Source folders ({len(valid_folders)}):")
    for i, folder in enumerate(valid_folders, 1):
        print(f"  {i}. {Path(folder).absolute()}")
    print(f"\nDuplicates folder: {Path(args.duplicates_folder).absolute()}")
    print(f"Similarity threshold: {args.threshold}")
    print("="*60)
    
    # Confirm before proceeding
    response = input("\n▶️  Proceed with scanning? (y/n): ").lower()
    if response != 'y':
        print("❌ Aborted by user.")
        sys.exit(0)
    
    # Create finder instance
    finder = DuplicateImageFinder(
        source_folders=valid_folders,
        duplicates_folder=args.duplicates_folder,
        similarity_threshold=args.threshold
    )
    
    # Run the process
    try:
        finder.process_images()
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user.")
        finder.print_summary()
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        finder.print_summary()
        sys.exit(1)


if __name__ == "__main__":
    main()