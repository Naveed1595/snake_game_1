# Simple Snake Game — Documentation

## What This Project Does

This is a classic **Snake game** built with Python's built-in `turtle` graphics library. The player controls a green square (the snake's head) using the arrow keys, guiding it around a black 600x600 window to eat red food dots. Each time the snake eats food:

- A new segment is added to its tail, making the snake longer.
- The score increases by 10 points.
- The game speeds up slightly, making it progressively harder.

The game ends (resets) if the snake hits the border of the screen or runs into its own body — at which point the score resets to zero, but the **high score** is remembered and displayed for the rest of the session.

---

## How to Play

| Key | Action |
|---|---|
| `Up` | Move up |
| `Down` | Move down |
| `Left` | Move left |
| `Right` | Move right |

The snake cannot reverse directly into itself — for example, if it's moving right, pressing `Left` is ignored until it changes direction another way. This is handled by the `go_up()`, `go_down()`, `go_left()`, and `go_right()` functions, each of which checks the *opposite* direction before allowing a turn.

---

## Core Concepts Used

### 1. The `turtle` Graphics Library
`turtle` is Python's beginner-friendly drawing module. Instead of drawing lines, this project repurposes "turtles" as game objects:
- `head` — the snake's head (a green square)
- `food` — the red circle the snake eats
- Each item in `segments` — a body segment (light green square) that trails behind the head

Every visible object on screen (head, food, body segments, score text) is its own `turtle.Turtle()` instance.

### 2. The Screen / Window Setup
```python
wn = turtle.Screen()
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)
```
`wn.tracer(0)` is important — it **turns off automatic screen updates**. Normally `turtle` redraws after every single movement, which looks jerky and is slow. By turning tracer off and manually calling `wn.update()` once per game loop, the whole frame (snake + food + score) updates smoothly and all at once.

### 3. Event-Driven Input (Keyboard Bindings)
```python
wn.onkeypress(go_up, "Up")
```
This is an example of **event-driven programming**: instead of the program constantly asking "did the user press a key yet?", it registers a *callback function* (`go_up`) that Python automatically runs whenever that specific key is pressed — even while the rest of the game loop is running.

### 4. The Game Loop
```python
while True:
    wn.update()
    # check collisions
    # move food if eaten
    # move body segments
    move()
    time.sleep(DELAY)
```
Almost every real-time game (not just this one) is built around a **loop that repeats forever**, doing a fixed set of steps each pass:
1. Redraw the screen
2. Check for anything that happened (collisions, eating food)
3. Update positions
4. Pause briefly (`time.sleep(DELAY)`) to control game speed

This pause is what makes the snake move at a *readable* speed instead of instantly — and shrinking `DELAY` over time is what makes the game speed up as you score more.

### 5. Collision Detection
The game uses **distance-based collision detection** rather than exact pixel matching:
```python
if head.distance(food) < 20:
```
Since the snake and food are drawn as fixed-size shapes, checking if the *distance* between their centers is smaller than a threshold (20 pixels) is a simple and reliable way to detect "did they touch?" This same technique is reused to check if the head has collided with any of its own body segments.

Border collisions are handled differently — by directly comparing the head's x/y coordinates to the edges of the window:
```python
if head.xcor() > WIDTH/2 - 10 or head.xcor() < -WIDTH/2 + 10 ...
```

### 6. Growing the Snake — Lists as Dynamic Data Structures
```python
segments = []
...
new_seg = turtle.Turtle()
segments.append(new_seg)
```
The snake's body is stored as a **Python list** of turtle objects. Every time food is eaten, a new segment turtle is created and added to the list — this is how the snake "grows." The list can hold any number of segments, growing dynamically as the game progresses.

### 7. The "Follow the Leader" Movement Trick
This is the cleverest part of the code, and worth understanding step by step:
```python
for index in range(len(segments)-1, 0, -1):
    x = segments[index-1].xcor()
    y = segments[index-1].ycor()
    segments[index].goto(x, y)

if len(segments) > 0:
    segments[0].goto(head.xcor(), head.ycor())

move()
```
Rather than tracking a full path history, each segment simply **moves to where the segment in front of it used to be**:
- The loop works **backwards** (from the tail toward the front) so that each segment "inherits" the previous position of the one ahead of it before that position gets overwritten.
- Segment `0` (the first body piece) moves to the head's *old* position.
- Finally, `move()` updates the head to its *new* position.

This produces the classic snake "trailing" effect using very little memory or computation — no need to store a full movement history.

### 8. Randomness (`random` module)
```python
x = random.randint(-WIDTH//2 + 20, WIDTH//2 - 20)
y = random.randint(-HEIGHT//2 + 20, HEIGHT//2 - 20)
```
When food is eaten, its next position is chosen randomly within the play area (with some margin so it doesn't spawn touching the wall). The coordinates are then **snapped to a grid** (`(x // MOVE_STEP) * MOVE_STEP`) so the food always lines up with the snake's fixed-size movement steps — this is what keeps the snake's straight-line movement able to align perfectly with the food.

### 9. Global Variables and State Management
```python
def reset_game():
    global score, DELAY, segments
```
Since `score`, `DELAY`, and `segments` are modified inside functions but were originally defined outside of them, the `global` keyword is required to tell Python "don't create a new local variable — modify the one that already exists at the top level." This is a common beginner stumbling block worth understanding: without `global`, changes made inside `reset_game()` would disappear as soon as the function ends.

### 10. Score Display with a Dedicated "Pen" Turtle
```python
pen = turtle.Turtle()
pen.hideturtle()
pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 16, "normal"))
```
A separate turtle (`pen`) is used purely for writing text — its own shape is hidden so only the text shows. Each time the score changes, `pen.clear()` wipes the old text before writing the updated score, avoiding overlapping text.

---

## Summary of Concepts at a Glance

| Concept | Where It's Used |
|---|---|
| Graphics library / drawing objects | `turtle.Turtle()` for head, food, segments, pen |
| Event-driven programming | `wn.onkeypress()` keyboard callbacks |
| Infinite game loop | `while True:` main loop |
| Distance-based collision detection | `head.distance(food)`, body collision check |
| Boundary/coordinate checking | Wall collision via `xcor()` / `ycor()` |
| Dynamic lists | `segments` list growing as snake eats |
| "Follow the leader" iteration | Reverse `for` loop moving segments |
| Randomness | `random.randint()` for food placement |
| Grid alignment | Snapping random coordinates to `MOVE_STEP` |
| Global state management | `global` keyword in `reset_game()` |
| Manual screen refresh | `wn.tracer(0)` + `wn.update()` |
| Timing/difficulty scaling | `time.sleep(DELAY)` with decreasing `DELAY` |

---

## Possible Improvements (Ideas for Extension)

- Add a "Game Over" screen instead of an instant reset.
- Add a pause feature (e.g., spacebar).
- Persist the high score to a file so it survives between runs.
- Add sound effects when eating food or crashing.
- Add obstacles or multiple food items.
