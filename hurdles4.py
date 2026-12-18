from cs1robots import*
load_world("worlds/hurdles4.wld")
h=Robot()
h.set_trace('blue')
def right():
    for i in range(3):
        h.turn_left()
h.turn_left

while not h.on_beeper():
    if h.right_is_clear():
        right()
        h.move()
    elif h.front_is_clear():
        h.move()
    else:
        h.turn_left()
h.pick_beeper()
