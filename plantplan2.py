def plantfunction(l):
	for n in range(l):
		for m in range(get_world_size()):
			i = get_pos_y()
			j = get_pos_x()
			if(can_harvest()):
				harvest()
			if((j+i)%3 == 1):
				till()
				plant(Entities.Carrot)
			elif((j+i)%3 == 2):
				plant(Entities.Tree)
			move(East)
		if(n != l-1):
			move(North)
		else:
			for r in range(l-1):
				move(South)
	
	while True:
		for n in range(l):
			for m in range(get_world_size()):
				i = get_pos_y()
				j = get_pos_x()
				if(can_harvest()):
					harvest()
					if((j+i)%3 == 1): 
						plant(Entities.Carrot)
					elif((j+i)%3 == 2):
						plant(Entities.Tree)
				if(get_water() <= 0.5):
					use_item(Items.Water)
				#if((j+i)%2):
					#use_item(Items.Weird_Substance)
				move(East)
			if(n != l-1):
				move(North)
			else:
				for r in range(l-1):
					move(South)