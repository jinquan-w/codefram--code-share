import Pumpkin1
import Sunflower


def plantfunction():
	
	for n in range(3):
		for m in range(get_world_size()):
			i = get_pos_y()
			j = get_pos_x()
			if((i<6 or i>15) and (j<6 or (j>7 and j<14) or j>15)):
				till()
				plant(Entities.Pumpkin)
			elif((i<6 or i>15) and ((j>5 and j<8) or (j>13 and j<16))):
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
			move(East)
		move(North)
	
	while True:
		pum1 = 0
		pum2 = 0
		pum3 = 0
		pum4 = 0
		pum5 = 0
		pum6 = 0
		for n in range(get_world_size()):
			for m in range(get_world_size()):
				i = get_pos_y()
				j = get_pos_x()
				if((i<6 or i>15) and (j<6 or (j>7 and j<14) or j>15)):
					if(can_harvest()):
						if(i>15 and j>15):
							pum1 += 1
						elif(i>15 and j>7):
							pum2 += 1
						elif(i>15):
							pum3 += 1
						elif(j>15):
							pum4 += 1
						elif(j>7):
							pum5 += 1
						else:
							pum6 += 1
					else:
						plant(Entities.Pumpkin)
					if(i == 21):
						if(j == 21):
							if(pum1 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
						if(j == 13):
							if(pum2 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
						if(j == 5):
							if(pum3 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
					elif(i == 5):
						if(j == 21):
							if(pum4 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
						if(j == 13):
							if(pum5 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
						if(j == 5):
							if(pum6 == 36):
								harvest()
							Pumpkin1.pumpkinReplant(6,6)
				
				elif((i<6 or i>15) and (j>5 and j<8) or (j>13 and j<16)):
					if((i == 5 or i == 21) and (j == 7 or j == 15)):
						Sunflower.sunflower_harvest(2,6)
				
				elif(can_harvest()):
					harvest()
					if((j+i)%3 == 1): 
						plant(Entities.Carrot)
					elif((j+i)%3 == 2):
						plant(Entities.Tree)
				if(get_water() <= 0.5):
					use_item(Items.Water)
				move(East)
			move(North)