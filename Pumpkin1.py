def pumpkinReplant(x,y):
	n = 0
	for i in range(y):
		for j in range(x):
			if(can_harvest() == False):
				plant(Entities.Pumpkin)
				if(get_water() <= 0.8 and num_items(Items.Water) > 2):
					use_item(Items.Water)
				n += 1
			if(j != x-1):
				if(i%2):
					move(East)
				else:
					move(West)
			elif(i != x-1):
				move(South)
	
		if(i == y-1):
			if(n == 0):
				harvest()
			for k in range(y-1):
				move(North)