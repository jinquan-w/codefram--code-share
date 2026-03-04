import wantSpawn


#耗时为cactus先行后竖的2倍耗时，评价为中杯

def cactusplant(n = 32):
	for i in range(n):
		if(get_ground_type() == Grounds.Grassland):
			till()
		plant(Entities.Cactus)
		if(i != 0):
			if(measure()<measure(West)):
				swap(West)
		if(i != n-1 or n == get_world_size()):
			move(East)
		else:
			for j in range(n-1):
				move(West)
				
def cactussort_1(n = 32, rol = True):
	if(rol):
		dir = East
	else:
		dir = North
	
	flag = True
	
	list = []
	
	for i in range(n-1):
		if(measure()>measure(dir)):
			swap(dir)
			list.append(True)
			flag = False
		else:
			list.append(False)
		move(dir)
	
	return (flag, list)
	

def cactusfarm_cross(n = 32, num = 999999999999999):
	
	def cacplant():
		cactusplant(n)
			
	def taskrol():
		return cactussort_1(n,True)
			
	def taskcol():
		return cactussort_1(n,False)
	
	while num_items(Items.Cactus) < num:
		rollist = []
		collist = []
		rolsplist = []
		colsplist = []
		for i in range(n):
			rollist.append(False)
			collist.append(False)
			rolsplist.append(0)
			colsplist.append(0)
		
		for i in range(n):
			wantSpawn.spawn_drone_done(cacplant)
			move(North)
		
		for i in range(1400):
				pass
		
		for i in range(n):
			rolsplist[i] = wantSpawn.spawn_drone_done(taskrol)
			move(North)
		
		flag = True
		while(flag):
			#释放竖向排列无人机
			for i in range(n):
				if(collist[i] == False):
					colsplist[i] = wantSpawn.spawn_drone_done(taskcol)
				move(East)
				
			#竖向排遍一次后从返回值更新横向有效表
			for i in range(n):
				if(rolsplist[i] != 0):
					(flag2, list) = wait_for(rolsplist[i])
					if flag2:
						rollist[i] = True
					else:
						for j in range(n-1):
							if(list[j]):
								collist[j+1] = False
								collist[j] = False
			
			#释放横向排列无人机
			for i in range(n):
				if(rollist[i] == False):
					rolsplist[i] = wantSpawn.spawn_drone_done(taskrol)
				move(North)
			
			#横向排遍一次后从返回值更新竖向有效表	
			for i in range(n):
				if(colsplist[i] != 0):
					(flag2, list) = wait_for(colsplist[i])
					if flag2:
						collist[i] = True
					else:
						for j in range(n-1):
							if(list[j]):
								rollist[j+1] = False
								rollist[j] = False
			
			flag = False
			for i in range(n):
				if(rollist[i] == False or collist[i] == False):
					flag = True
					break
					
		harvest()



#set_world_size(31)
#cactusfarm_cross(31)



