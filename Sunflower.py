import moveToPo

def sunflower_harvest(x,y): #y要是偶数
	sunn = 0
	sunx = 0
	suny = 0
	set1 = []
	x0 = get_pos_x()
	y0 = get_pos_y()
	for i in range(y):
		for j in range(x):
			m = measure()
			if(m == None):
				m = 0
				break
			#if(sunn <= m):
				#sunn = m
			if(m == 15):
				sunx = get_pos_x()
				suny = get_pos_y()
				set1.append((sunx,suny))
				if(len(set1)>4):
					set1.pop(0)
			if(j != x-1):
				if(i%2):
					move(East)
				else:
					move(West)
			elif(i != y-1):
				move(South)
		if(m == 0):
			break
		if(i == y-1):
			for k in range(y-1):
				move(North)
	
	for i in range(y):
		for j in range(x):
			for (sunx,suny) in set1:
				moveToPo.moveToPosition(sunx,suny)
				harvest()
				set1.remove((sunx,suny))
	moveToPo.moveToPosition(x0,y0)
	
	for i in range(y):
		for j in range(x):
			if(can_harvest()):
				harvest()
			if(get_ground_type() == Grounds.Grassland):
				till()
			plant(Entities.Sunflower)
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
				
				
				
def sunflower_harvest_more(x,y,drone,num = 999999999999999):
	l = 4
	for i in range(4):
		if((x/l)**2<=drone):
			break
		l += 2
	
	m = x/l
	n = y/l
	for i in range(m):
		for j in range(n):
			if(i!=0 or j!=0):
				def task():
					moveToPo.moveToPosition((i+1)*l-1,(j+1)*l-1)
					while(num_items(Items.Power)<num):
						sunflower_harvest(l,l)
				spawn_drone(task)
	moveToPo.moveToPosition(l-1,l-1)
	while(num_items(Items.Power)<num):
		sunflower_harvest(l,l)
				
				
				
				
				
				