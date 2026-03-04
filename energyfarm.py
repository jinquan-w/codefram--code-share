import Sunflower
import moveToPo
import till1
import wantSpawn

clear()
for n in range(get_world_size()):
	wantSpawn.spawn_drone_done(till1.till_1)
	move(North)

for x in range(4):
	for y in range(8):
		if(x != 3 or y != 7):
			def task():
				moveToPo.moveToPosition(x*8+7,y*4+3)
				while (num_items(Items.Power) < 10000000):
					Sunflower.sunflower_harvest(8,4)
			wantSpawn.spawn_drone_done(task)

moveToPo.moveToPosition(31,31)
while (num_items(Items.Power) < 10000000):
	Sunflower.sunflower_harvest(8,4)
