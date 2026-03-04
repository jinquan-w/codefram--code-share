import grass


def drone_function():
	while True:
		harvest()
		move(East)

clear()
for n in range(get_world_size()-1):
	spawn_drone(drone_function)
	move(North)

drone_function()