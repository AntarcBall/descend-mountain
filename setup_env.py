"""
Setup script to help configure the API key in the .env file
"""

def set_api_key():
    """
    Function to help set the API key in the .env file
    """
    import os
    from dotenv import load_dotenv
    
    print("Google Elevation API Key Setup")
    print("=" * 40)
    
    # Load existing .env file to check current value
    load_dotenv()
    current_key = os.getenv('GOOGLE_ELEVATION_API_KEY', 'not found')
    
    print(f"Current API key status: {'Set' if current_key != 'not found' and current_key != 'YOUR_API_KEY_HERE' else 'Not set properly'}")
    
    if current_key != 'not found':
        print(f"Current value: {'*' * len(current_key) if len(current_key) > 4 else current_key}")
    
    print("\nEnter your Google Elevation API key (or press Enter to keep current):")
    new_key = input("> ").strip()
    
    if new_key:  # If user entered a new key
        # Update the .env file
        with open('.env', 'r') as file:
            lines = file.readlines()
        
        # Update the API key line
        updated_lines = []
        for line in lines:
            if line.startswith('GOOGLE_ELEVATION_API_KEY='):
                updated_lines.append(f'GOOGLE_ELEVATION_API_KEY={new_key}\n')
            else:
                updated_lines.append(line)
        
        with open('.env', 'w') as file:
            file.writelines(updated_lines)
        
        print(f"API key updated in .env file!")
    else:
        print("No changes made.")
    
    print("\nTo use real elevation data:")
    print("1. Make sure your API key is properly set")
    print("2. Ensure the Elevation API is enabled in your Google Cloud project")
    print("3. Run main.py once to fetch and cache the real elevation data")
    print("4. Subsequent runs will use the cached data (no API calls needed)")


if __name__ == "__main__":
    set_api_key()