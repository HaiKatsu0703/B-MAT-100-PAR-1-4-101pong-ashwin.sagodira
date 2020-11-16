#!/usr/bin/env python3
from tkinter import*
import math
import sys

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


def display(x0, y0, z0, x1, y1, z1, n):
	U = vector(x0, y0, z0)
	V = vector(x1, y1, z1)
	player = vector(40,360, 0)
	diff = sub_vector(V, U)
	time = move(x0, y0, z0, x1, y1, z1, n)
	s = str(n)
	ang = angle(diff)
	print("The velocity vector of the ball is:")
	print("(%.2f, %.2f, %.2f)" % diff)
	print("At time t + %.0f" % n + ", ball coordinates will be:")
	print("(%.2f, %.2f, %.2f)" % time)
	if check(x0, y0, z0, x1, y1, z1, n):
		print("The incidence angle is:")
		if ang < 0:
			ang *= -1
			
		print("%.2f degrees" % ang)
	else:
		print("The ball won’t reach the paddle.")

def main(args):
	if len(args) != 8:
		exit(84)
	if float(args[7]) < 0:
		exit(84)
	for arg in args:
		try:
			res = float(args[1]), float(args[2]), float(args[3]),
			float(args[4]), float(args[5]), float(args[6]), int(args[7])
		except ValueError:
			exit(84)
	if isinstance(int(args[7]), float):
		exit(84)
	display(float(args[1]), float(args[2]), float(args[3]), float(args[4]),
	 float(args[5]), float(args[6]), int(args[7]))


args = sys.argv
player = vector(0,0,0)

main(args)


