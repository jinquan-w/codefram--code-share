import Sunflower
import corrot
import Treasure
import moveToPo
import till1

def spawn_drone_done(g):
	while(spawn_drone(g) == None):
		continue

def drone_function1():
	Treasure.Treasuredig(3,3,6)
	
def drone_function2():
	Treasure.Treasuredig(9,3,6)
		
def drone_function3():
	Treasure.Treasuredig(15,3,6)

def drone_function4():
	Treasure.Treasuredig(21,3,6)

def drone_function5():
	Treasure.Treasuredig(27,3,6)

def drone_function6():
	Treasure.Treasuredig(3,29,6)
	
def drone_function7():
	Treasure.Treasuredig(9,29,6)
	
def drone_function8():
	Treasure.Treasuredig(15,29,6)
	
def drone_function9():
	Treasure.Treasuredig(21,29,6)

def drone_function10():
	Treasure.Treasuredig(27,29,6)
		
def drone_function11():
	while True:
		moveToPo.moveToPosition(3,9)
		while True:
			Sunflower.sunflower_harvest(4,4)
			for i in range(4):
				move(East)

def drone_function12():
	while True:
		moveToPo.moveToPosition(3,17)
		while True:
			Sunflower.sunflower_harvest(4,4)
			for i in range(4):
				move(East)

def drone_function13():
	while True:
		moveToPo.moveToPosition(3,25)
		while True:
			Sunflower.sunflower_harvest(4,4)
			for i in range(4):
				move(East)

def drone_function14():
	while True:
		moveToPo.moveToPosition(3,13)
		while True:
			corrot.corrotplant(4,4)
			for i in range(4):
				move(East)
		
clear()
for n in range(get_world_size()):
	if(get_pos_y() > 5 and get_pos_y() < 26):
		spawn_drone_done(till1.till_1)
	move(North)

moveToPo.moveToPosition(10,10)
spawn_drone_done(drone_function1)
spawn_drone_done(drone_function2)
spawn_drone_done(drone_function3)
spawn_drone_done(drone_function4)
spawn_drone_done(drone_function5)
spawn_drone_done(drone_function6)
spawn_drone_done(drone_function7)
spawn_drone_done(drone_function8)
spawn_drone_done(drone_function9)
spawn_drone_done(drone_function10)
spawn_drone_done(drone_function11)
spawn_drone_done(drone_function12)
spawn_drone_done(drone_function13)
spawn_drone_done(drone_function14)
while True:
	moveToPo.moveToPosition(3,21)
	while True:
		corrot.corrotplant(4,4)
		for i in range(4):
			move(East)