import turtle
import math

def draw_tree(t, branch_length, angle, level):
    if level <= 0:
        return
    
    t.forward(branch_length)
    pos = t.position()
    heading = t.heading()
    t.right(angle)
    draw_tree(t, branch_length * math.cos(math.radians(angle)), angle, level - 1)
    t.setposition(pos)
    t.setheading(heading)
    t.left(angle)
    draw_tree(t, branch_length * math.cos(math.radians(angle)), angle, level - 1)
    t.setposition(pos)
    t.setheading(heading)


def main():
    try:
        level = int(input("Введіть рівень рекурсії (рекомендується 5-10): "))
        if level < 0 or level > 12:
            print("Рівень рекурсії має бути від 0 до 12.")
            return
    except ValueError:
        print("Помилка: введіть ціле число.")
        return

    color_choice = input("Оберіть колір (1: червоний, 2: зелений, 3: синій): ")
    colors = {'1': 'red', '2': 'green', '3': 'blue'}
    color = colors.get(color_choice, 'black')

    # Налаштовуємо екран
    screen = turtle.Screen()
    screen.title("Фрактал 'Дерево Піфагора'")
    screen.bgcolor("white")
    
    screen.tracer(0)

    # Створюємо об'єкт черепахи
    t = turtle.Turtle()
    t.speed(0)
    t.color(color)
    t.hideturtle()
    t.penup()
    t.goto(0, -screen.window_height() // 2 + 20)
    t.left(90)  # Спрямовуємо вгору
    t.pendown()

    # Малюємо дерево
    draw_tree(t, 100, 30, level)
    screen.update()
    screen.exitonclick() 


if __name__ == "__main__":
    main()