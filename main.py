import Sunflower

clear()
for i in range(get_world_size()):
		for j in range(get_world_size()):
			if(i<8 and j<8):
				till()
				plant(Entities.Sunflower)
			else:
				if(can_harvest()):
					harvest()
				if((j+i)%3 == 1):
					till()
					plant(Entities.Carrot)
				elif((j+i)%3 == 2):
					plant(Entities.Tree)
			if((i+j)%2):
				use_item(Items.Weird_Substance) 
			move(East)
		move(North)

while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if(i<8 and j<8):
				if(i == 7 and j == 7):
					Sunflower.sunflower_harvest(8,8)
			
			elif(can_harvest()):
				harvest()
				if((j+i)%3 == 1): 
					plant(Entities.Carrot)
				elif((j+i)%3 == 2):
					plant(Entities.Tree)
			if(get_water() <= 0.5):
				use_item(Items.Water)
			if((i+j)%2):
				use_item(Items.Weird_Substance) 
			move(East)
		move(North)