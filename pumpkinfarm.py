import Pumpkin2
import moveToPo
import till1
import wantSpawn


clear()
for n in range(get_world_size()):
	wantSpawn.spawn_drone_done(till1.till_1)
	move(North)

address1 = [(1,9), (9,1), (1,25), (9,17), (17,9), (25,1), (17,25), (25,17)]
address2 = [(8,8), (0,16), (16,0), (8,24), (16,16), (24,8), (24,24)]

moveToPo.moveToPosition(0,0)

for (x,y) in address1:
	def task1():
		moveToPo.moveToPosition(x,y)
		Pumpkin2.pumpkinplantpro2(6,6)
	wantSpawn.spawn_drone_done(task1)

for (x,y) in address2:
	def task2():
		moveToPo.moveToPosition(x,y)
		Pumpkin2.pumpkinplantpro2(8,8)
	wantSpawn.spawn_drone_done(task2)

Pumpkin2.pumpkinplantpro2(8,8)