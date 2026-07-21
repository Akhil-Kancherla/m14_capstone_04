from wizardlib import *
from random import randint
#################
#   Functions   #
#################

# Move the player
def move(pressed_key):
    global speed
    if pressed_key == "w":
        move_up(wizard, speed)
    elif pressed_key == "a":
        move_left(wizard, speed)
    elif pressed_key == "s":
        move_down(wizard, speed)
    elif pressed_key == "d":
        move_right(wizard, speed)
    elif pressed_key == "p":
        pause()

# Add an enemy into the game
def add_enemy(x, y, animate_direction):
    global enemy 
    global time
    enemy = add_image("images/enemies/skeleton.png", 100)
    position_element(enemy, x, y)
    distance = 50
    time = 3
    if animate_direction == "up":
        animate_up(enemy, distance, time, True)
    elif animate_direction == "right":
        animate_right(enemy, distance, time, True)
    elif animate_direction == "down":
        animate_down(enemy, distance, time, True)
    else:
        animate_left(enemy, distance, time, True)
    check_collision(enemy, wizard, sub_health)

# Add an obstacle
def add_pit(x, y):
    global pit
    pit = add_image("images/obstacles/pit2.png", 100)
    position_element(pit, x, y)
    check_collision(pit, wizard, sub_health)

# Subtract health from the player
def sub_health():
    global health
    health = health - 1
    position_element(wizard, start_x, start_y)
    update_hearts()
    if health <= 0:
        clear()
        after_death = add_text("You lost!", 50)
        position_element(after_death, "center", "center")
    else:
        update_hearts()

# Add health when a player picks up the powerup
def add_health():
    global health
    health = health + 1
    update_hearts()
    remove_element(powerup)

# Update the hearts on the screen
def update_hearts():
    global hearts
    update_text(hearts, "❤️" * health)  # hearts, "❤️" * health

# Displays pause screen / help menu
def pause():
    fade_in(scroll)
    fade_in(button)
    fade_in(display_message)
    update_text(display_message, pause_message)

# Loads the game
def load_game():
    fade_out(scroll)
    fade_out(button)
    fade_out(display_message)
    fast_keydown(move)
def new_level():
    global level
    global time 
    time = time - 2
    level = level + 1
    update_text(level_text, f"level {level}")
    random_x = randint(100, 1000)
    random_y = randint(100, 600)
    add_enemy(random_x, random_y, "right")
    if level >= 5:
        clear()
        after_win = add_text("You Win!", 50)
        position_element(after_win, "center", "center")
    else:
        position_element(wizard, start_x, start_y)
        

def remove_powerup():
    global speed
    remove_element(speed_boost)
    speed = speed + 20

def pit_2():
    global health
    health = health - 2
    position_element(wizard, start_x, start_y)
    update_hearts()
    if health <= 0:
        clear()
        after_death = add_text("You lost!", 50)
        position_element(after_death, "center", "center")
    else:
        update_hearts()
    
#################
#   Main code   #
#################

# Ask the player their name and how many hearts they want to start with
name = input("What is your name, Wizard?") 
num_hearts = int(input("How many hearts would you like to start with?"))

# Wizard's starting positions and health
start_x = 75
start_y = 75
wizard = add_image("images/wizards/wizard.png", 100)
position_element(wizard, start_x, start_y)
level = 1
speed = 10
level_text = add_text(f"level {level}", 50)
position_element(level_text, "right", 0)
# add wwizard house
wizards_house = add_image("images/houses/wizards_house.png", 250)
position_element(wizards_house, "right", "bottom")
check_collision(wizards_house, wizard, new_level)
health = num_hearts
pressed_key = fast_keydown(move)
pit2 = add_image("images/obstacles/pit3.png", 100)
position_element(pit2, 1500, "bottom" )
# Add the scene
add_background("images/bg.jpg")

# Adds the wizard and hearts to the screen
hearts = add_text("❤️" * health, 70)  # "❤️" * health, 70

bound_element(wizard)
        
# Message for the welcome screen
message = f"""
Welcome Wizard {name}.

You have been sent on a quest to find the 
magic potion in a castle far away.

Good luck!
"""

# Message for the pause screen / help menu
pause_message = """
    Avoid the enemies!
    Get the potion for health!
    Once you run out of hearts it's game over.
    CONTROLS
    w - move up
    s = move down
    a = move left
    d = move right
"""

# Add enemies and obstacles into the game
add_enemy("center", "center", "up")
add_enemy("center", 150, "left")
add_enemy(50, 500, "right")
add_enemy("right", 100, "down")
add_pit(300, 500)

# Code for the powerup
powerup = add_image("images/powerups/power.png", 100)
position_element(powerup, 500, 500)
check_collision(powerup, wizard, add_health)
#speed boost
speed_boost = add_image("images/powerups/power4.png", 100)
position_element(speed_boost, "center", "bottom")
check_collision(wizard, speed_boost, remove_powerup)
check_collision(wizard, pit2, pit_2)
# Pause menu background, text, and positioning
scroll = add_image("images/other/board.png", 500)
position_element(scroll, "center", 250)
display_message = add_text(message, 20)
position_element(display_message, "center", 315)  # New code

# Button for the welcome and pause menus.
button = add_button("Proceed")
position_element(button, "center", 475)
click(button, load_game)



