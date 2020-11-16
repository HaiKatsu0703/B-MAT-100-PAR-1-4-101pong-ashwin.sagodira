##
## EPITECH PROJECT, 2020
## Makefile
## File description:
## 101-pong
##
SRC	=	src/101pong.py	\

OBJ	=	$(SRC)

NAME =	101pong

all:
	cp --o $(SRC) $(NAME)
clean:
	rm $(NAME)
	rm -f *.o
	rm -f *.c~
	rm -f *.~
	rm -f *.h~
	rm -f *.gcno
	rm -f *.gcda

fclean: clean

re: fclean
