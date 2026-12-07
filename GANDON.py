import random
def hit_power():
    return random.randint(15, 40) 
print(" ДОБРО ПОЖАЛОВАТЬ НА СУПЕР-АРЕНУ! \n")
player_name = input("Введите имя вашего бойца: ")
player_hp = 100
robot_hp = 100

print(f"\nБой начался! У каждого по {player_hp} HP.")
print("-" * 40)
while player_hp > 0 and robot_hp > 0:
    input("\nНажмите Enter, чтобы нанести удар...")
    p_hit = hit_power()
    r_hit = hit_power()
    robot_hp = robot_hp - p_hit
    player_hp = player_hp - r_hit
    print(f" {player_name} вмазал на {p_hit} урона! (У Робота осталось: {robot_hp} HP)")
    print(
        f" Робот ответил на {r_hit} урона! (У {player_name} осталось: {player_hp} HP)"
    )
    print("-" * 40)
print("\nИТОГ БОЯ:")
if player_hp <= 0 and robot_hp <= 0:
    print(" Невероятно! Взаимный нокаут! Оба бойца пали.")
elif robot_hp <= 0:
    print(f" ПОБЕДА! {player_name} уничтожил машину!")
else:
    print("ПОРАЖЕНИЕ... Робот празднует победу на твоих костях.")