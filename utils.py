from constants import *
def wrap_position(x, y, width, height):
    return x % width, y % height

def point_for(radius, nuked = False):
    if radius >= ASTEROID_MIN_RADIUS * 3:
        pts = 2
    elif radius >= ASTEROID_MIN_RADIUS * 2:
        pts = 4
    else:
        pts = 6
    if nuked:
        pts = pts // 2
    return pts
