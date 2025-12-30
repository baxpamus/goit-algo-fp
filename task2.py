import turtle

def pythagoras_tree(length, level):
    if level == 0:
        return
    turtle.forward(length)

    turtle.left(30)
    pythagoras_tree(length * 0.7, level - 1)

    turtle.right(30)

    turtle.right(30)
    pythagoras_tree(length * 0.7, level - 1)

    turtle.left(30)

    turtle.backward(length)


def main():
    level = int(input("Введіть рівень рекурсії: "))

    turtle.speed(0)
    turtle.color("brown")
    turtle.hideturtle()

    turtle.left(90)
    turtle.penup()
    turtle.goto(0, -300)
    turtle.pendown()

    pythagoras_tree(120, level)

    turtle.done()


if __name__ == "__main__":
    main()