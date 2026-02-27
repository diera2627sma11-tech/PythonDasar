import turtle
from PIL import image
 def save_as_jpg ( canvas , fileName ):
    # same as before
    ...
def drawRectangle ( ttl, x, y , width , height ):
    """ Draw a rectangle of dimensions width and height , with upper"""
    ttl . up ()
    ttl . goto(x , y)
    ttl . setheading (0)
    ttl . down ()
    for i in range (2):
       ttl . forward ( width)
       ttl . right (90)
       ttl . forward ( height)
       ttl . right (90)
       ttl . up ()
def drawTriangle