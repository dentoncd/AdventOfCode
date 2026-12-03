with open("input.txt", "r") as file:
    robot_pos = file.read().strip()

order = 'rvbgyo'
waypoints = 'oygbvr' * 3000

optimized_robot_pos = "".join(sorted(robot_pos, key=order.index)) # uo: 3865, o: 6271

i = 0
distance = 0

for w in waypoints:
    if i < len(optimized_robot_pos):
        if w == optimized_robot_pos[i]:
            i += 1
        distance += 1
    else:
        break

print(distance)