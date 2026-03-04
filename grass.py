def garss_harvest(x = 1,num = 999999999999999):
	y0 = get_pos_y()
	while(num_items(Items.Hay)<num):
		for n in range(x):
			for m in range(get_world_size()):
				if(num_unlocked(Unlocks.Plant)):
					
					if((n+m+y0)%2 == 0 and can_harvest()):
						harvest()
					if(get_ground_type() == Grounds.Soil):
						till()
					if((n+m+y0)%2 and get_entity_type() != Entities.Bush):
						plant(Entities.Bush)
					#if((n+m+y0)%2 == 0 and get_water() <= 0.5 and num_items(Items.Water) > 2):
						#use_item(Items.Water)
				else:
					if(can_harvest()):
						harvest()
					if(get_ground_type() == Grounds.Soil):
						till()
					if(get_water() <= 0.5 and num_items(Items.Water) > 2):
						use_item(Items.Water)	
				move(East)
			if(n != x-1):
				move(North)
			else:
				if(x == get_world_size()):
					move(North)
				else:
					for r in range(x-1):
						move(South)
					
					
def garss_harvestpro(drone,num = 999999999999999):
	if(get_world_size()>drone):
		l = get_world_size()//drone
	else:
		drone = get_world_size()
		l = 1
	for i in range(drone-1):
		def task():
			for j in range(l*(i+1)):
				move(North)
			garss_harvest(l,num)
		spawn_drone(task)
	garss_harvest(l,num)
	
	
	
	
	
					