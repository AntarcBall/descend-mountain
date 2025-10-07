#!/usr/bin/env python3
"""
Satellite Image Cache Manager
Simple utility to manage cached satellite images
"""

from visualizer import list_satellite_cache, clear_satellite_cache
import sys


def main():
    """Main cache manager interface"""
    if len(sys.argv) < 2:
        print("Satellite Image Cache Manager")
        print("=" * 30)
        print("Usage:")
        print("  python cache_manager.py list   - List all cached images")
        print("  python cache_manager.py clear  - Clear all cached images")
        print("  python cache_manager.py info   - Show cache information")
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        list_satellite_cache()
    elif command == "clear":
        response = input("Are you sure you want to clear all satellite cache? (y/N): ")
        if response.lower().startswith('y'):
            clear_satellite_cache()
        else:
            print("Cache clear cancelled")
    elif command == "info":
        print("Satellite Image Cache Information")
        print("=" * 35)
        list_satellite_cache()
        print("\nCache files are stored as: satellite_cache_[lat]_[lon]_z[zoom]_[size].png")
        print("These files are automatically created when fetching satellite images")
        print("and will be reused on subsequent runs to avoid redundant API calls.")
    else:
        print(f"Unknown command: {command}")
        print("Use 'list', 'clear', or 'info'")


if __name__ == "__main__":
    main()