import pgzrun
import random
WIDTH = 400
HEIGHT = 400
def draw():
    r=225
    g=0
    b=random.randint(0,255)
    radius = 100
    for i in range(15):
        screen.draw.circle((WIDTH//2, HEIGHT//2),radius,(r,g,b))
        r=r-10
        g=g+10
        radius=radius-5



pgzrun.go()
