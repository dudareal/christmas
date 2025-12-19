import turtle
import random

screen = turtle.Screen()
screen.bgcolor("midnight blue")
screen.title("Happy Christmas!")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def desenhar_triangulo(tamanho, x, y, cor):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(cor)
    t.begin_fill()
    for _ in range(3):
        t.forward(tamanho)
        t.left(120)
    t.end_fill()

def desenhar_estrela(x, y, tamanho):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    for _ in range(5):
        t.forward(tamanho)
        t.right(144)
    t.end_fill()

def desenhar_bolinha(x, y, cor, tamanho=10):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(cor)
    t.begin_fill()
    t.circle(tamanho)
    t.end_fill()

t.penup()
t.goto(-30, -200)
t.pendown()
t.color("saddle brown")
t.begin_fill()
for _ in range(2):
    t.forward(60)
    t.left(90)
    t.forward(50)
    t.left(90)
t.end_fill()

cores_arvore = ["forest green", "dark green", "green"]
tamanhos = [200, 150, 100]
posicoes_y = [-150, -50, 50]

for i in range(3):
    x = -tamanhos[i] / 2
    desenhar_triangulo(tamanhos[i], x, posicoes_y[i], cores_arvore[i % len(cores_arvore)])

desenhar_estrela(-15, 130, 30)

cores_bolinhas = ["red", "gold", "magenta", "cyan", "silver"]
for _ in range(20):
    x = random.randint(-80, 80)
    y = random.randint(-140, 100)
    cor = random.choice(cores_bolinhas)
    tamanho = random.randint(5, 12)
    desenhar_bolinha(x, y, cor, tamanho)

t.color("white")
for _ in range(50):
    x = random.randint(-400, 400)
    y = random.randint(-300, 300)
    tamanho = random.randint(2, 5)
    desenhar_bolinha(x, y, cor, tamanho)

t.penup()
t.goto(0, -250)
t.color("white")
style = ('Arial', 20, 'bold')
t.write("Feliz Natal!", align="center", font=style)

screen.mainloop()