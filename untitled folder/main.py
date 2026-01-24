import math

def calculate_circumference(radius):
    """
    Calculate the circumference of a circle given its radius.
    
    Parameters:
    radius (float): The radius of the circle.
    
    Returns:
    float: The circumference of the circle.
    """
    return 2 * math.pi * radius

# Example usage
if __name__ == "__main__":
    radius = 5.0
    circumference = calculate_circumference(radius)
    print(f"The circumference of a circle with radius {radius} is {circumference:.2f}")