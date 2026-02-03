import os
import sys
import time

def shutdown():
  
    print("Shutting down the program...")
    print("Performing cleanup operations...")
    

    
    print("Cleanup completed.")
    print("Exiting the program.")
    
  
    sys.exit(0)


def main():
   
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
