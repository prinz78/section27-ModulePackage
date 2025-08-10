
import turtle as t
import math


width_can = 1200.0
height_can = 700.0
stx_can = 100.0
sty_can = -100.0

courbe = t

t.setup(width=t.window_width(),height=t.window_height(),startx=None,starty=None)

t.title("Gestion de stock")
print(t.pos())

t.speed(10)
t.hideturtle()
t.pencolor('white')
t.setx(-t.window_width()/2)
print(t.pos())
t.showturtle()
t.pencolor('blue')

t.forward(t.window_width())
t.setx(-t.window_width()/2.5)
t.sety(-t.window_height()/2)
t.left(90)
print(t.pos()[0])
t.forward(t.window_height())



print(f"Largeur : {t.window_width()}, Hauteur : {t.window_height()} ")

list_courbe = [50,20,100,40,30,140]

vx=t.pos()[0]

print(t.pos()[0])

t.speed(1)
courbe.shapesize(2, 2, 6)

courbe.sety(list_courbe[0])

for i,j in enumerate(list_courbe):

    rad = math.atan2(list_courbe[i], vx)
    deg = math.degrees(rad)
    crb = 30

    if rad >= 0 and 0 <= deg <= 90:
        print(i," " ,j)

        courbe.seth(deg)
        courbe.forward(crb)
        #courbe.sety(list_courbe[i])
        print(math.degrees(rad))
        crb = crb + 30

    elif deg > 90 and deg <= 180 :

        rad *= -1
        deg = 360 - deg
        print(i, " ", j)

        courbe.seth(deg)
        courbe.forward(crb)
        #courbe.sety(list_courbe[i])
        print(math.degrees(rad))
        crb = crb + 30

#t.seth(210)
#t.forward(t.window_width())
#t.seth(90)


#astamp = t.stamp()

#t.clear()

#t.color('blue')
#t.width(3)

#t.forward(100)
#t.left(120)
#t.forward(100)
#t.left(120)
#t.forward(100)
#t.right(90)
#t.forward(200)


#t.home()


t.mainloop()

#t.end_fill()




