# myfile.py

import datetime
import platform

def main():
    print("=== Jenkins Python Test Script ===")
    
    # Show current time
    now = datetime.datetime.now()
    print(f"Current date and time: {now}")

    # Show Python version
    print(f"Python version: {platform.python_version()}")

    # Show system info
    print(f"Running on: {platform.system()} {platform.release()}")
    
    # Simple computation
    x = 10
    y = 5
    print(f"{x} + {y} = {x + y}")
    print(f"{x} * {y} = {x * y}")
    
    print("Script executed successfully!")

if __name__ == "__main__":
    main()
