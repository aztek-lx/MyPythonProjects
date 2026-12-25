import random
import time
import turtle

head = turtle.Turtle()
head.shape("square")
head.color("black")

total_pellets = 10
pellets = []

for idx in range(total_pellets):
    pellet = turtle.Turtle()
    print(pellet)
    pellet.penup()
    pellet.speed(0)
    pellet.shape("square")
    pellet.color("blue")
    pellet.goto(random.randint(-200, 200), random.randint(-200, 200))
    pellets.append(pellet)

score_writer = turtle.Turtle()
score_writer.penup()
score_writer.goto(180, 180)
score_writer.color("white")
score_writer.ht()

summary_writer = turtle.Turtle()
summary_writer.penup()
summary_writer.goto(0, 0)
summary_writer.color("white")
summary_writer.ht()

has_moved = 0


def turn_right():
    if head.heading() != 180.0:
        head.setheading(0.0)


def turn_left():
    if head.heading() != 0.0:
        head.setheading(180.0)


def turn_up():
    if head.heading() != 270.0:
        head.setheading(90.0)


def turn_down():
    if head.heading() != 90.0:
        head.setheading(-90.0)


move_count = 0

screen = head.screen
screen.bgcolor("khaki")

screen.onkey(turn_right, "d")
screen.onkey(turn_left, "a")
screen.onkey(turn_up, "w")
screen.onkey(turn_down, "s")
screen.listen()

collected = [False] * total_pellets
tail = []
finished = False

while not finished:
    move_count += 1
    score_writer.write(len(tail), align="center", font=("Courier", 24, "normal"))

    for idx in range(len(pellets)):
        if not collected[idx]:
            if head.distance(pellets[idx]) < 20:
                collected[idx] = True
                pellets[idx].color("green")
                tail.append(pellets[idx])
                score_writer.clear()

    # Move trailing body pieces backward from the end
    for i in range(len(tail) - 1, 0, -1):
        prev_x = tail[i - 1].xcor()
        prev_y = tail[i - 1].ycor()
        tail[i].goto(prev_x, prev_y)

    # Move the first tail piece to where the head currently is
    if len(tail) > 0:
        head_x = head.xcor()
        head_y = head.ycor()
        tail[0].st()
        tail[0].goto(head_x, head_y)

    head.forward(20)

    if head.xcor() > 10:
        has_moved = 1

    if len(tail) == total_pellets:
        if abs(head.xcor()) < 20 and abs(head.ycor()) < 20:
            finished = True
            time.sleep(1)
            head.clear()
            head.ht()
            for piece in tail:
                piece.ht()

            summary_writer.write(
                "Steps Taken: " + str(move_count),
                align="center",
                font=("Courier", 24, "normal"),
            )

    time.sleep(0.1)
turtle.mainloop()