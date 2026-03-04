import plantplan2
import till1
import moveToPo
import Pumpkin1
import Pumpkin2
import Sunflower
import corrot
import companion
import wantSpawn
import Treasure
import cactus

clear()
for n in range(get_world_size()):
	if(get_pos_y() < 6 or get_pos_y() > 17):
		wantSpawn.spawn_drone_done(till1.till_1)
	move(North)

for x in range(4): # 混合种植
	for y in range(3):
		def task():
			moveToPo.moveToPosition(x*8,y*4+6)
			companion.companionplant(8,4,Items.Wood) #可以设定Item和extreme提高目标产量
		wantSpawn.spawn_drone_done(task)

for x in range(4): # 南瓜种植
	for y in range(2):
		def task():
			moveToPo.moveToPosition(x*8,y*18)
			Pumpkin2.pumpkinplantpro(6,6)
		wantSpawn.spawn_drone_done(task)

def task(): # 仙人掌种植
	moveToPo.moveToPosition(0,24)
	cactus.cactusminifarm(16,8)
wantSpawn.spawn_drone_done(task)

def task(): # 太阳花种植——还有一个主无人机
	moveToPo.moveToPosition(7,18+5)
	while True:
		Sunflower.sunflower_harvest(2,6)
		for i in range(8):
			move(East)	
wantSpawn.spawn_drone_done(task)

for x in range(2): # 宝藏发掘
	def task():
		Treasure.Treasuredig(x*8+20,28,8)
	wantSpawn.spawn_drone_done(task)

moveToPo.moveToPosition(7,5)
while True:
	Sunflower.sunflower_harvest(2,6)
	for i in range(8):
		move(East)
