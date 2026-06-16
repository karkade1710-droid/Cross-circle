import turtle

pen = turtle.Turtle()
pen.pencolor("violet")
pen.speed(0)
pen.pensize(6)
pen.hideturtle()

screen = turtle.Screen()
screen.setup(0.5,0.5)
screen.title("game")
screen.bgcolor("light pink")



def field(x,y):
        for i in range (3):
            for i in range (3):
                pen.penup()
                pen.goto(x, y)
                pen.pendown()
                for a in range(4):
                    pen.forward(100)
                    pen.right(90)
                x += 100
            x = x - 300
            y -= 100

field(-150,150)

def draw_x(x,y):
    pen.color("magenta")
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.goto(x + 100, y - 100)
    pen.penup()
    pen.goto(x+100,y)
    pen.pendown()
    pen.goto(x, y - 100)

def draw_o(x,y):
    pen.color("magenta")
    pen.penup()
    pen.goto(x + 50 , y -100)
    pen.pendown()
    pen.circle(50)

listxxoo = [
    0,0,0,
    0,0,0,
    0,0,0]

flag = ["cross"]
def draw_x_o(x,y):
    if -150 < x < -50:
        cell_x = -150
        cell_index = 0
    elif -50 < x < 50:
        cell_x = -50
        cell_index = 1
    elif 50 < x < 150:
        cell_x = 50
        cell_index = 2

    if 150 > y > 50:
        cell_y = 150
        cell_index += 0
    elif 50 > y > -50:
        cell_y = 50
        cell_index += 3
    elif -50 > y > -150:
        cell_y = -50
        cell_index += 6
    
    if listxxoo[cell_index] == 0:
        if flag[0] == "cross":
            draw_x(cell_x,cell_y)
            listxxoo[cell_index] = "cross"
            flag[0] = "circle"
            win("cross")

        elif flag[0] == "circle":
            draw_o(cell_x,cell_y)
            listxxoo[cell_index] = "circle"
            flag[0] = "cross"
            win("circle")

win = []

def win(stoto):
    win = False
    if listxxoo[0] == stoto and listxxoo[1] == stoto and listxxoo[2] == stoto:
        win =True
    elif listxxoo[3] == stoto and listxxoo[4] == stoto and listxxoo[5] == stoto:
        win =True
    elif listxxoo[6] == stoto and listxxoo[7] == stoto and listxxoo[8] == stoto:
        win =True
    elif listxxoo[0] == stoto and listxxoo[3] == stoto and listxxoo[6] == stoto:
        win =True
    elif listxxoo[1] == stoto and listxxoo[4] == stoto and listxxoo[7] == stoto:
        win =True
    elif listxxoo[2] == stoto and listxxoo[5] == stoto and listxxoo[8] == stoto:
        win =True
    elif listxxoo[0] == stoto and listxxoo[4] == stoto and listxxoo[8] == stoto:
        win =True
    elif listxxoo[3] == stoto and listxxoo[4] == stoto and listxxoo[2] == stoto:
        win =True
    
    if win == True:
        pen.penup()
        pen.goto(0,200)
        pen.pendown()
        pen.write(arg=f"{stoto}win" ,font=(None,50,"normal"), align= "center")
        
        

screen.onclick(draw_x_o)
screen.listen()


screen.mainloop()
