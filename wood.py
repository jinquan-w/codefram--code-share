def wood_harvest(x = 1, weird = False):
	for n in range(x):
		for m in range(get_world_size()):
			if(can_harvest()):
				harvest()
			if((n+m)%2):
				if(num_unlocked(Unlocks.Trees)):
					plant(Entities.Tree)
				else:
					plant(Entities.Bush)
				if(weird):
					if(num_items(Items.Fertilizer)):
						use_item(Items.Fertilizer)
					else:
						use_item(Items.Weird_Substance)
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