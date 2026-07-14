import turtle
import time
import random

DELAY = 0.1
WIDTH = 600
HEIGHT = 600
MOVE_STEP = 20

# Set up the screen
wn = turtle.Screen()
wn.title("Simple Snake - Beginner Friendly")
wn.bgcolor("black")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)  # turn off animation for manual updates

# Create snake head
head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Create food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

segments = []

# Score tracking
score = 0
high_score = 0

# Pen for score
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, HEIGHT//2 - 40)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 16, "normal"))

# Functions to change direction
def go_up():
	if head.direction != "down":
		head.direction = "up"

def go_down():
	if head.direction != "up":
		head.direction = "down"

def go_left():
	if head.direction != "right":
		head.direction = "left"

def go_right():
	if head.direction != "left":
		head.direction = "right"

def move():
	x = head.xcor()
	y = head.ycor()
	if head.direction == "up":
		head.sety(y + MOVE_STEP)
	if head.direction == "down":
		head.sety(y - MOVE_STEP)
	if head.direction == "left":
		head.setx(x - MOVE_STEP)
	if head.direction == "right":
		head.setx(x + MOVE_STEP)

# Keyboard bindings
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# Main game loop
def reset_game():
	global score, DELAY, segments
	time.sleep(0.5)
	head.goto(0, 0)
	head.direction = "stop"
	# Hide segments
	for seg in segments:
		seg.goto(1000, 1000)
	segments = []
	score = 0
	DELAY = 0.1
	pen.clear()
	pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 16, "normal"))

while True:
	wn.update()

	# Check for collisions with border
	if head.xcor() > WIDTH/2 - 10 or head.xcor() < -WIDTH/2 + 10 or head.ycor() > HEIGHT/2 - 10 or head.ycor() < -HEIGHT/2 + 10:
		reset_game()

	# Check for collision with food
	if head.distance(food) < 20:
		# Move food to random spot
		x = random.randint(-WIDTH//2 + 20, WIDTH//2 - 20)
		y = random.randint(-HEIGHT//2 + 20, HEIGHT//2 - 20)
		# Align to grid
		x = (x // MOVE_STEP) * MOVE_STEP
		y = (y // MOVE_STEP) * MOVE_STEP
		food.goto(x, y)

		# Add a segment
		new_seg = turtle.Turtle()
		new_seg.speed(0)
		new_seg.shape("square")
		new_seg.color("lightgreen")
		new_seg.penup()
		segments.append(new_seg)

		# Shorten the delay to speed up
		DELAY = max(0.02, DELAY - 0.002)

		# Increase score
		score += 10
		if score > high_score:
			high_score = score
		pen.clear()
		pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 16, "normal"))

	# Move the end segments first in reverse order
	for index in range(len(segments)-1, 0, -1):
		x = segments[index-1].xcor()
		y = segments[index-1].ycor()
		segments[index].goto(x, y)

	# Move segment 0 to where head is
	if len(segments) > 0:
		x = head.xcor()
		y = head.ycor()
		segments[0].goto(x, y)

	move()

	# Check for head collision with body segments
	for seg in segments:
		if seg.distance(head) < 20:
			reset_game()
			break

	time.sleep(DELAY)

wn.mainloop()

# Controls: Use arrow keys to move the snake.
# Eat the red food to grow and score points.
# Avoid hitting the walls or your own body.
# The game speeds up as you eat more food.
