def corrotplant(x,y):
	for i in range(y):
		for j in range(x):
			if(can_harvest()):
				harvest()
			if(j%2):
				if(get_ground_type() == Grounds.Grassland):
					till()
				plant(Entities.Carrot)
				if(get_water() <= 0.8 and num_items(Items.Water) > 2):
						use_item(Items.Water)
			if(j != x-1):
				if(i%2):
					move(East)
				else:
					move(West)
			elif(i != y-1):
				move(South)
		if(i == y-1):
			for k in range(y-1):
				move(North)