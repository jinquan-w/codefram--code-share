import moveToPo

	
def sunflowerplan2(y, drone):
	list = []
	x = get_world_size()
	gold = num_items(Items.Gold)
	onegold = 2**(num_unlocked(Unlocks.Mazes)-1)
	x0 = get_pos_x()
	y0 = get_pos_y()
	
	for i in range(9):
		list.append([])
	for n in range(y):
		for m in range(x):
			if(get_ground_type() == Grounds.Grassland):
				till()
			plant(Entities.Sunflower)
			sun = measure()-7
			while((m<x//2 and sun<5) or (m>=x//2 and sun>4)):
				harvest()
				plant(Entities.Sunflower)
				sun = measure()-7
			if(n%2):
				list[sun].append((x0+x-1-m,y0+n))
			else:
				list[sun].append((x0+m,y0+n))
			if(sun>3):
				if(get_water()<0.5 and num_items(Items.Water)>2):
					use_item(Items.Water)
			if(m != x-1):
				if(n%2):
					move(West)
				else:
					move(East)
		if(n!=y-1):
			move(North)
		else:
			if(y%2):
				move(East)
			for i in range(y-1):
				move(South)
	
	i = 0
	while(i<9):
		if(i == 0):
			moveToPo.moveToPosition(x0,y0)
		elif(i == 4):
			moveToPo.moveToPosition(x0+x//2,y0)
		
		sunn = len(list[8-i])
		
		for j in range(sunn):
			if(i%2):
				(m,n) = list[8-i][sunn-1-j]
			else:
				(m,n) = list[8-i][j]
			moveToPo.moveToPosition(m,n)
			harvest()		
		
		if(measure()):#解决如果15和11叶片数量对应植株个数为0
			list[measure()-7].remove((get_pos_x(),y0))
			harvest()
		plant(Entities.Bush)
		use_item(Items.Weird_Substance,onegold)
		harvest()
		
		while(num_items(Items.Gold)-gold != drone*onegold):
			pass
		i += 1
		gold = num_items(Items.Gold)
		till()

	for i in range(x-get_pos_x()):
		move(East)
	for i in range(get_pos_y()-y0):
		move(South)


	
def sunflowerplan2_pre():
	
	moveToPo.moveToPosition(3,3)
	plant(Entities.Tree)
	plant_type, (x, y) = get_companion()
	while(plant_type == Entities.Carrot):
		harvest()
		plant(Entities.Tree)
		plant_type, (x, y) = get_companion()
	moveToPo.moveToPosition(x,y)
	plant(plant_type)
	moveToPo.moveToPosition(3,3)
	while(num_items(Items.Fertilizer)<1):
		pass
	use_item(Items.Fertilizer)
	while(can_harvest() == False):
		pass
	harvest()
	clear()


	
def sunflowerplan2_more(drone,num = 999999999999999):
	y = get_world_size()//drone
	#sunflowerplan2_pre()
	
	for i in range(drone-1):
		def task():
			for j in range(y*(i+1)):
				move(North)
			while num_items(Items.Power)<num :
				sunflowerplan2(y,drone)
		spawn_drone(task)
	
	while num_items(Items.Power)<num :
		sunflowerplan2(y,drone)





