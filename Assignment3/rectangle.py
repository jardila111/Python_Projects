
from graphics import *

def main():
    # Set up the window
    win_width = 400
    win_height = 400
    win = GraphWin("Rectangle Info", win_width, win_height)
    win.setBackground("white")

    # Instructions
    instruction = Text(Point(win_width / 2, 20), "Click two opposite corners of the rectangle")
    instruction.draw(win)

    # Get two mouse clicks
    p1 = win.getMouse()
    p2 = win.getMouse()

    # Draw the rectangle
    rectangle = Rectangle(p1, p2)
    rectangle.setFill("lightgrey")
    rectangle.setOutline("black")
    rectangle.draw(win)

    # Compute dimensions
    length = abs(p2.getX() - p1.getX())
    width = abs(p2.getY() - p1.getY())
    area = length * width
    perimeter = 2 * (length + width)

    # Display area and perimeter
    result_text = f"Area: {area:.2f} units²   |   Perimeter: {perimeter:.2f} units"
    result = Text(Point(win_width / 2, win_height - 20), result_text)
    result.draw(win)

    # Wait for a final click before closing
    exit_msg = Text(Point(win_width / 2, win_height - 5), "Click anywhere to exit.")
    exit_msg.setSize(8)
    exit_msg.setTextColor("darkgray")
    exit_msg.draw(win)

    win.getMouse()
    win.close()

main()