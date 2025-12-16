from graphics import *

def main():

    principal = input("Enter the principal amount: ")
    apr = input("Enter the apr %: ")

    principal_num = float(principal)
    apr_num = float(apr)
    rate = float(apr_num) / 100 # Converting the apr% into fraction for calculation purposes
    maturity = 10
    result_list = [] # list required for solution purposes purposes

    future_value = principal_num # aux variable to compound the calculation each year
    for _ in range(1, maturity + 1):
        future_value += future_value * rate
        # print(future_value)
        result_list.append(future_value) # creating a list with every result of the for loop calculation
    #print(result_list)

    max_value = round(max(result_list), 0) # creating the values for the axis label
    mid_max_value =max_value/2 # creating the values for the axis label
    max_value_str = str(max_value) # creating the values for the axis label
    mid_max_value_str = str(mid_max_value) # creating the values for the axis label
    # print(max_value)

    heights = [item / max_value for item in result_list] # Calculating the fraction required to scale the height of the columns
    height_label = [item / 1000 for item in result_list] # normalizing to base 1000 the results for columns labels

    #print(heights)

    base_height_rectangle = 250
    base_width_rectangle = 30
    scale = [item * base_height_rectangle for item in heights] # calculating the scaled height of the columns
    h1 = scale[0] # Fraction to scale column's height
    h2 = scale[1]
    h3 = scale[2]
    h4 = scale[3]
    h5 = scale[4]
    h6 = scale[5]
    h7 = scale[6]
    h8 = scale[7]
    h9 = scale[8]
    h10 = scale[9]
    #print(scale)
    #print(h1)

    hl1 = round(height_label[0], 2) # results for labeling purposes.
    hl2 = round(height_label[1], 2)
    hl3 = round(height_label[2], 2)
    hl4 = round(height_label[3], 2)
    hl5 = round(height_label[4], 2)
    hl6 = round(height_label[5], 2)
    hl7 = round(height_label[6], 2)
    hl8 = round(height_label[7], 2)
    hl9 = round(height_label[8], 2)
    hl10 = round(height_label[9], 2)
    #print(hl1)


# Plotting the solution


    win = GraphWin("Future Value Calculator", 450, 285)


    label_graph_title = Point(240, 265 * 1)
    label_graph_title = Text(label_graph_title, "INTEREST GAIN THROUGH THE YEARS (x 1000 CAD)")
    label_graph_title.setSize(10)
    label_graph_title.draw(win)

    label_point_min = Point(30, 250 * 1)
    my_label_min = Text(label_point_min, "0")
    my_label_min.setSize(8)
    my_label_min.draw(win)

    label_point_mid = Point(30, 250 * 0.5)
    my_label_mid = Text(label_point_mid, mid_max_value_str)
    my_label_mid.setSize(8)
    my_label_mid.draw(win)

    label_point_max = Point(30, (290 - h10))
    label_point_max = Text(label_point_max, max_value_str)
    label_point_max.setSize(8)
    label_point_max.draw(win)


# Frame of the graph design

    y0 = Rectangle(Point(60, 5), Point(430, 280))
    y0.setOutline("blue")
    y0.draw(win)

    y1 = Rectangle(Point(90, base_height_rectangle), Point(120, 290 - h1))
    y1.setFill("blue")
    y1.setOutline("black")
    y1.draw(win)

    y2 = Rectangle(Point(90 + base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle, 290 - h2))
    y2.setFill("blue")
    y2.setOutline("black")
    y2.draw(win)

    y3 = Rectangle(Point(90 + 2 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 2, 290 - h3))
    y3.setFill("blue")
    y3.setOutline("black")
    y3.draw(win)

    y4 = Rectangle(Point(90 + 3 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 3, 290 - h4))
    y4.setFill("blue")
    y4.setOutline("black")
    y4.draw(win)

    y5 = Rectangle(Point(90 + 4 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 4, 290 - h5))
    y5.setFill("blue")
    y5.setOutline("black")
    y5.draw(win)

    y6 = Rectangle(Point(90 + 5 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 5, 290 - h6))
    y6.setFill("blue")
    y6.setOutline("black")
    y6.draw(win)

    y7 = Rectangle(Point(90 + 6 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 6, 290 - h7))
    y7.setFill("blue")
    y7.setOutline("black")
    y7.draw(win)

    y8 = Rectangle(Point(90 + 7 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 7, 290 - h8))
    y8.setFill("blue")
    y8.setOutline("black")
    y8.draw(win)

    y9 = Rectangle(Point(90 + 8 * base_width_rectangle, base_height_rectangle),
                   Point(120 + base_width_rectangle * 8, 290 - h9))
    y9.setFill("blue")
    y9.setOutline("black")
    y9.draw(win)

    y10 = Rectangle(Point(90 + 9 * base_width_rectangle, base_height_rectangle),
                    Point(120 + base_width_rectangle * 9, 290 - h10))
    y10.setFill("blue")
    y10.setOutline("black")
    y10.draw(win)

    # Column label

    label_y1= Point(100, ( 282.5 - h1))
    label_y1 = Text(label_y1, hl1)
    label_y1.setSize(8)
    label_y1.draw(win)

    label_y2 = Point(100 +(1 * base_width_rectangle), (282.5 - h2))
    label_y2 = Text(label_y2, hl2)
    label_y2.setSize(8)
    label_y2.draw(win)

    label_y3 = Point(100 + (2 * base_width_rectangle), (282.5 - h3))
    label_y3 = Text(label_y3, hl3)
    label_y3.setSize(8)
    label_y3.draw(win)

    label_y4 = Point(100 + (3 * base_width_rectangle), (282.5 - h4))
    label_y4 = Text(label_y4, hl4)
    label_y4.setSize(8)
    label_y4.draw(win)

    label_y5 = Point(100 + (4 * base_width_rectangle), (282.5 - h5))
    label_y5 = Text(label_y5, hl5)
    label_y5.setSize(8)
    label_y5.draw(win)

    label_y6 = Point(100 + (5 * base_width_rectangle), (282.5 - h6))
    label_y6 = Text(label_y6, hl6)
    label_y6.setSize(8)
    label_y6.draw(win)

    label_y7 = Point(100 + (6 * base_width_rectangle), (282.5 - h7))
    label_y7 = Text(label_y7, hl7)
    label_y7.setSize(8)
    label_y7.draw(win)

    label_y8 = Point(100 + (7 * base_width_rectangle), (282.5 - h8))
    label_y8 = Text(label_y8, hl8)
    label_y8.setSize(8)
    label_y8.draw(win)

    label_y9 = Point(100 + (8 * base_width_rectangle), (282.5 - h9))
    label_y9 = Text(label_y9, hl9)
    label_y9.setSize(8)
    label_y9.draw(win)

    label_y10 = Point(100 + (9 * base_width_rectangle), (282.5 - h10))
    label_y10 = Text(label_y10, hl10)
    label_y10.setSize(8)
    label_y10.draw(win)

    win.getMouse()

main()





