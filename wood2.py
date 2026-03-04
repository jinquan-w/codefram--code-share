def woodplant(t = 1, num = 1000000000099999):
	while num_items(Items.Wood) < num:
		x = get_pos_x()
		y = get_pos_y()
		for j in range(t):
			for i in range(get_world_size()):
				xp = 0
				yp = 1
				if((x+y+i+j)%2 and can_harvest()):
					while((xp+yp)%2 or type != Entities.Grass):
							harvest()
							if(get_ground_type() == Grounds.Grassland):
								till()
							plant(Entities.Tree)
							type, (xp,yp)= get_companion()
					if(get_water()<0.8 and num_items(Items.Water) > 2):
						use_item(Items.Water)
				move(East)
			if(j != t-1):
				move(North)
			else:
				for k in range(t-1):
					move(South)
			
def woodplant_more(drone, num = 1000000000099999):
	l = get_world_size()//drone
	for i in range(drone-1):
		def task():
			for j in range(l*(i+1)):
				move(North)
			woodplant(l,num)
		spawn_drone(task)
	woodplant(l,num)