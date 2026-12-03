with open("input.txt", "r") as file:
    robot_pos = file.read().strip()

waypoints = 'roygbv' * 3000

i = 0
distance = -1

for w in waypoints:
    if i < len(robot_pos):
        if w == robot_pos[i]:
            i += 1
        distance += 1
    else:
        break

print(distance)