# Snake Game

A classic Snake game built with Python Turtle graphics. Eat food, grow longer, and avoid walls and yourself!

## Features

- **Snake Movement**: Smooth continuous movement in four directions
- **Food Collection**: Eat food to grow and score points
- **Score Tracking**: Keep track of your score
- **Collision Detection**: Hit walls or yourself = game over
- **Increasing Difficulty**: Game speeds up as snake grows
- **Smooth Animation**: Turtle graphics with frame updates
- **Leaderboard**: Track high scores

## How to Play

1. **Run the game**: `python main.py`

2. **Controls**:
   - **Up Arrow** - Move up
   - **Down Arrow** - Move down
   - **Left Arrow** - Move left
   - **Right Arrow** - Move right

3. **Objective**:
   - Eat white food squares to grow
   - Avoid hitting walls or your own tail
   - Try to get the highest score!

## File Structure

```
snake_game/
├── main.py              # Game entry point
├── snake.py             # Snake class
├── food.py              # Food class
├── scoreboard.py        # Scoreboard class
├── data.txt             # High score storage
├── mosso.py            # Alternative movement
└── __pycache__/
```

## Requirements

- Python 3.x (turtle is included)

## Game Components

### Snake Class (`snake.py`)

```python
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
    
    def create_snake(self):
        for i in range(3):
            new_segment = turtle.Turtle()
            new_segment.shape("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(x=0 - (i * 20), y=0)
            self.segments.append(new_segment)
    
    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        
        self.head.forward(10)
    
    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)
    
    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)
    
    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)
    
    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)
    
    def extend(self):
        last_segment = self.segments[-1]
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(last_segment.xcor(), last_segment.ycor())
        self.segments.append(new_segment)
```

### Food Class (`food.py`)

```python
class Food(turtle.RawTurtle):
    def __init__(self):
        self.food = turtle.Turtle()
        self.food.shape("square")
        self.food.color("blue")
        self.food.penup()
        self.refresh()
    
    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.food.goto(random_x, random_y)
```

### Scoreboard Class (`scoreboard.py`)

```python
class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()
    
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score}  High Score: {self.high_score}", 
                  align="center", font=("Courier", 24, "normal"))
    
    def increase_score(self):
        self.score += 1
        self.update_scoreboard()
    
    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Courier", 24, "normal"))
    
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        self.score = 0
        self.update_scoreboard()
    
    def save_high_score(self):
        with open("data.txt", "w") as file:
            file.write(str(self.high_score))
    
    def load_high_score(self):
        try:
            with open("data.txt", "r") as file:
                self.high_score = int(file.read())
        except FileNotFoundError:
            self.high_score = 0
```

### Main Game (`main.py`)

```python
from turtle import Turtle, Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

# Setup
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

# Game objects
snake = Snake()
food = Food()
scoreboard = Scoreboard()

# Controls
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# Game loop
game_on = True
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    # Detect food collision
    if snake.head.distance(food.food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()
    
    # Detect wall collision
    if (snake.head.xcor() > 280 or snake.head.xcor() < -280 or
        snake.head.ycor() > 280 or snake.head.ycor() < -280):
        game_on = False
        scoreboard.game_over()
    
    # Detect tail collision
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_on = False
            scoreboard.game_over()

screen.exitonclick()
```

## Game Physics

### Movement

- Snake moves continuously in the direction it's heading
- Each segment follows the segment in front of it
- Smooth movement with 10-pixel increments

### Food

- Randomly placed on screen at game start and after eating
- Coordinates are random integers from -280 to 280

### Collision

- **Wall**: Game ends if head goes beyond ±280
- **Body**: Game ends if head touches any segment (except itself)
- **Food**: Snake grows and score increases

### Growth

- Each food eaten adds one segment to the tail
- New segment spawns at last segment's position

## Game Configuration

### Change Game Speed

```python
time.sleep(0.05)  # Faster (lower is faster)
```

### Change Snake Color

```python
new_segment.color("green")
```

### Change Food Color

```python
self.food.color("red")
```

### Change Starting Size

```python
for i in range(5):  # Start with 5 segments instead of 3
```

### Change Screen Size

```python
screen.setup(width=800, height=800)
# Also adjust collision bounds to ±400
```

## Difficulty Levels

### Easy

```python
time.sleep(0.2)  # Slow game
starting_segments = 2
```

### Medium

```python
time.sleep(0.1)  # Default speed
starting_segments = 3
```

### Hard

```python
time.sleep(0.05)  # Fast game
starting_segments = 4
```

## Enhancement Ideas

1. **Acceleration**: Speed increases gradually

   ```python
   self.game_speed = 0.1
   self.game_speed *= 0.95  # After each food
   ```

2. **Power-ups**: Special food items
   - Shield: Protect from one collision
   - Slow: Temporary speed reduction
   - Fast: Temporary speed increase

3. **Obstacles**: Walls to navigate around

   ```python
   class Obstacle:
       def __init__(self, x, y):
           self.obstacle = turtle.Turtle()
           self.obstacle.goto(x, y)
   ```

4. **Multiple Levels**: Increasing difficulty

   ```python
   level = 1
   time.sleep(0.1 / level)
   ```

5. **Pause/Resume**: Pause game temporarily

   ```python
   screen.onkey(pause_game, "p")
   ```

6. **Leaderboard**: Top 10 scores

   ```python
   def save_score(name, score):
       # Save to file or database
       pass
   ```

7. **Sound Effects**: Add audio on events
8. **Themes**: Different colors, styles, backgrounds

## Tips for High Scores

1. **Avoid corners**: Don't trap yourself
2. **Plan ahead**: Think two moves ahead
3. **Create patterns**: Chase your tail in patterns
4. **Stay calm**: Rushing leads to mistakes
5. **Practice**: Muscle memory helps

## Keyboard Controls

| Key | Action |
|-----|--------|
| ↑ | Move up |
| ↓ | Move down |
| ← | Move left |
| → | Move right |

## Turtle Graphics Reference

```python
turtle.shape("square")       # Set shape
turtle.color("white")        # Set color
turtle.penup()              # Don't draw
turtle.goto(x, y)           # Move to position
turtle.setheading(90)       # Set direction (0=east, 90=north)
turtle.forward(10)          # Move forward
turtle.distance(x, y)       # Distance to point
```

## Troubleshooting

**Game is too fast/slow?**

- Adjust `time.sleep()` value

**Snake doesn't respond to input?**

- Check `screen.listen()` is called
- Verify key bindings are correct

**Game doesn't detect collisions?**

- Check collision distance values
- Verify coordinate boundaries

**Score not saving?**

- Check `data.txt` file exists
- Verify file write permissions

## Project Learning

This project teaches:

- Object-oriented programming
- Turtle graphics
- Game loops
- Collision detection
- File I/O (saving scores)
- Keyboard input handling

## Resources

- Turtle Graphics: <https://docs.python.org/3/library/turtle.html>
- Snake Game: <https://en.wikipedia.org/wiki/Snake_(video_game)>
- Game Development: <https://www.gamedev.net/>

## Fun Facts

- Original Snake released on mobile phones in 1997
- Inspired by the Arcade game Nibbles
- One of the most played games of all time
- Still played on phones, web, and computers

Play Snake! 🐍
