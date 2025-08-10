import turtle as t
import math as m


t.speed(3)
t.shapesize(2, 2, 6)

ax = 200
ay = -400


rad = m.atan2(ay,ax)

print("Rad :  ",rad)

if rad >= 0:

    t.forward(100)

    t.seth(m.degrees(rad))
    print("Degree :  ",m.degrees(rad))
    t.forward(200)

    t.seth(70)
    t.forward(200)

    t.seth(-40)
    t.forward(200)
else:
    rad *= -1
    t.forward(100)

    t.seth(m.degrees(rad))
    print("Degree :  ", m.degrees(rad))
    t.forward(200)

    t.seth(70)
    t.forward(200)

    t.seth(-40)
    t.forward(200)





t.mainloop()