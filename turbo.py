import turtle

screen = turtle.Screen()
screen.bgcolor("white")

tree = turtle.Turtle()
tree.speed(0)
tree.left(90)
tree.penup()
tree.goto(0, -250)
tree.pendown()

def draw_tree(branch_length):

    if branch_length > 5:

        tree.pensize(branch_length / 10)

        if branch_length < 30:
            tree.color("green")
        else:
            tree.color("brown")

        tree.forward(branch_length)

        tree.right(20)
        draw_tree(branch_length - 15)

        tree.left(40)
        draw_tree(branch_length - 15)

        tree.right(20)
        tree.backward(branch_length)

draw_tree(100)

turtle.done()