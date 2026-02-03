import os
import sys
import time

def shutdown():
    """
    Shutdown function that performs cleanup operations and exits the program.
    """
    print("Shutting down the program...")
    print("Performing cleanup operations...")
    
    # Perform any cleanup operations here
    # For example: close files, disconnect databases, etc.
    
    print("Cleanup completed.")
    print("Exiting the program.")
    
    # Exit the program
    sys.exit(0)


def main():
    """
    Main function to demonstrate the shutdown function.
    """
    print("Program started.")
    print("Press Ctrl+C to shutdown the program.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nKeyboard interrupt received.")
        shutdown()


if __name__ == "__main__":
    main()
