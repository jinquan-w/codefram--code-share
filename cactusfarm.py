import cactus
import till1
import moveToPo

def drone_function1():
	cactus.cactusplant2()
	cactus.cactusSort(True)

def drone_function2():
	cactus.cactusSort(False)

def spawn_drone_done(g):
	a = spawn_drone(g)
	while( a == None):
		a = spawn_drone(g)
	return a

clear()

for n in range(get_world_size()-1):
	spawn_drone_done(till1.till_1)
	move(North)
till1.till_1()
move(North)
	
while True:#num_items(Items.Cactus) < 33554432:
	moveToPo.moveToPosition(0,0)
	
	set = []
	for n in range(get_world_size()-1):
		set.append(spawn_drone_done(drone_function1))
		move(North)
	drone_function1()
	move(North)
	
	while(len(set)):
		for a in set:
			if(has_finished(a)):
				set.remove(a)
	
	#moveToPo.moveToPosition(0,0)
	
	for n in range(get_world_size()-1):
		set.append(spawn_drone_done(drone_function2))
		move(East)
	drone_function2()
	
	while(len(set)):
		for a in set:
			if(has_finished(a)):
				set.remove(a)
	
	harvest()