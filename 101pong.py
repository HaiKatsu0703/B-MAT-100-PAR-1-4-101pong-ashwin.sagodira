#!/usr/bin/env python
from tkinter import*
import math
import sys

"""
win = Tk()
win.title('101_Pong')

img_player = PhotoImage(file = "image/player.gif")
img_ball = PhotoImage(file = "image/ball.gif")

canvas = Canvas(win, width=1280,height=720, bg = "black")
canvas.pack()

player = canvas.create_image(40,360, image = img_player)   

ball = canvas.create_image(150, 360, image = img_ball)

vx = 10;
vy = 10;

#----------------------------Paddle movement------------------------------------

def move_down(event):
    canvas.itemconfig(player, image = img_player)
    xp,yp = canvas.coords(player)
    yp = yp + 20
    if yp > 680:
        yp = yp - 20
    canvas.coords(player,xp,yp)

def move_up(event):
    canvas.itemconfig(player, image = img_player)
    xp,yp = canvas.coords(player)
    yp = yp - 20
    if yp < 40:
        yp = yp + 20
    canvas.coords(player,xp,yp)
"""
#----------------------------------Ball-----------------------------------------

def vector(x, y, z):
	return (x, y, z)

def add_vector(U, V):
	return (U[0] + V[0], U[1] + V[1], U[2] + V[2])
	
def sub_vector(U, V):
	return (U[0] - V[0], U[1] - V[1], U[2] - V[2])

def coefficient(m, u):
	return (m * u[0], m * u[1], m * u[2])
	
def norm(U):
	return (math.sqrt((U[0] * U[0]) + (U[1] * U[1]) + (U[2] * U[2])))

def move(x0, y0, z0, x1, y1, z1, n):
	U = (x0, y0, z0)
	V = (x1, y1, z1)
	diff = sub_vector(V, U)
	return (add_vector(V, coefficient(n, diff)))
		
def check(x0, y0, z0, x1, y1, z1, n):
	U = (x0, y0, z0)
	V = (x1, y1, z1)
	diff = sub_vector(V, U)
	dest = add_vector(V, coefficient(n, diff))
	return (dest[0] <= 0)

def angle(U):
	return (math.degrees(math.asin(U[2]/norm(U))))
"""
def pong():
    global vx,vy
    canvas.itemconfig(ball, image = img_ball)
    xp,yp = canvas.coords(player)
    xb,yb = canvas.coords(ball)
    if xb > 1272:
        vx = -vx
    if xb < 8:
        vx = -vx
    if yb > 712:
        vy = -vy
    if yb < 8:
        vy = -vy
    if xp - 10 <xb<xp + 10 and yp - 35 <yb< yp + 35:
        vx = -vx	
        
    canvas.coords(player,xp, yp)
    canvas.coords(ball,xb + vx,yb + vy)
    win.after(40,pong)
"""   
#-------------------------Ball/Player collision---------------------------------

def display(x0, y0, z0, x1, y1, z1, n):
	U = vector(x0, y0, z0)
	V = vector(x1, y1, z1)
	player = vector(40,360, 0)
	diff = sub_vector(V, U)
	time = move(x0, y0, z0, x1, y1, z1, n)
	s = str(n)
	ang = angle(diff)
	sys.stdout.write("The velocity vector of the ball is: \n")
	sys.stdout.write("(%.2f, %.2f, %.2f)" % diff + "\n")
	sys.stdout.write("At time t + %.0f" % n + ", ball coordinates will be: \n")
	sys.stdout.write("(%.2f, %.2f, %.2f)" % time + "\n")
	if check(x0, y0, z0, x1, y1, z1, n):
		sys.stdout.write("The incidence angle is: \n")
		if ang < 0:
			ang *= -1
			
		sys.stdout.write("%.2f degrees" % ang + "\n")
	else:
		sys.stdout.write("The ball won’t reach the paddle. \n")


def main(args):
	display(float(args[1]), float(args[2]), float(args[3]), float(args[4]), float(args[5]), float(args[6]), float(args[7]))


args = sys.argv
player = vector(0,0,0)

main(args)

#display(1.1, 3, 5, -7, 9, 2, 4)


#win.mainloop()
#win.bind('<Up>', move_up)
#win.bind('<Down>', move_down)
#win.bind('<space>', play)



