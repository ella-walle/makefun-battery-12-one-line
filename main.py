#!/usr/bin/env python3

import os
import sys

def write_entry():
    """
    Write the battery excuse to the output file.
    The battery's final excuse at 12% - a humorous take on choosing between navigation and dignity.
    """
    entry_text = "At 12% I had to choose between your maps and your dignity, and frankly neither one was getting you home."
    
    # Try to write to /output/entry.txt first
    output_paths = ["/output/entry.txt", "./output/entry.txt"]
    
    for output_path in output_paths:
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Write the entry with explicit UTF-8 encoding
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(entry_text)
            return
        except (IOError, OSError) as e:
            # Log error for debugging but continue to next path
            print(f"Failed to write to {output_path}: {e}", file=sys.stderr)
            continue
    
    # If all paths fail, print to stdout as fallback
    print(entry_text, file=sys.stdout, flush=True)

if __name__ == "__main__":
    write_entry()