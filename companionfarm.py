import moveToPo
import companion
import wantSpawn

clear()

for x in range(4):
	for y in range(8):
		if(x != 3 or y != 7):
			def task():
				moveToPo.moveToPosition(x*8,y*4)
				companion.companionplant(8,4,Items.Wood,True) #可以设定Item和extreme提高目标产量
			wantSpawn.spawn_drone_done(task)


moveToPo.moveToPosition(24,28)
companion.companionplant(8,4,Items.Wood,True)