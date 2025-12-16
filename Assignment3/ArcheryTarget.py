
from graphics import *


def draw_target(win, center, base_radius):
    # Define colors from outermost to innermost
    colors = ["white", "black", "blue", "red", "yellow"]

    # Draw from outermost to innermost circle
    for i in range(5, 0, -1):
        radius = i * base_radius
        circle = Circle(center, radius)
        circle.setFill(colors[5 - i])
        circle.setOutline("black")
        circle.draw(win)


def main():
    # Set up window size based on total radius
    base_radius = 20
    total_radius = base_radius * 5
    win_size = total_radius * 2 + 20  # Add some padding

    win = GraphWin("Archery Target", 300, 300)
    win.setBackground("lightgray")

    # Define center point
    center = Point( 150, 150)

    draw_target(win, center, base_radius)

    # Wait for user click before closing
    win.getMouse()
    win.close()


main()

