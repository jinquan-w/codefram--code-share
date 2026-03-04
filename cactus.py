import moveToPo
import wantSpawn

def measurecactus(D):
	n = measure(D)
	if(n):
		return n
	else:
		return 0

def cactusplant1():
	cactusnumber = [3,3,3,3,4,4,3,3,3,3]
	for i in range(32):
		if(get_ground_type() == Grounds.Grassland):
			till()
		plant(Entities.Cactus)
		use_item(Items.Water)
		height = measure()
		while((i<17 and height > 4) or (i > 16 and height < 5) or cactusnumber[height] == 0):
			if(i !=0 and measurecactus(West)<height and cactusnumber[height] > 0):
				swap(West)
				cactusnumber[measure()] +=1
				quick_print(measure(),"-1")
				cactusnumber[height] -=1
				quick_print(height,"+1")
				use_item(Items.Fertilizer)
				harvest()
			elif(measurecactus(West) == height):
				while(can_harvest() == False):
					n = 0
				till()
				till()
			else:
				use_item(Items.Fertilizer)
				harvest()
			plant(Entities.Cactus)
			height = measure()
		cactusnumber[height] -= 1
		quick_print(height,"+1")
		if(i != 0):
			swap(West)
		move(East)

def cactusplant2(n = 32):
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


def cactusSort(p,n = 32,i = 0,j = 31,flagd = True):		
	if(p):
		if(flagd):
			d1 = East
			d2 = West
		else:
			d1 = West
			d2 = East
	else:
		if(flagd):
			d1 = North
			d2 = South
		else:
			d1 = South
			d2 = North
	
	if(flagd == False):
		for k in range(j-i):
			move(d2)
	if(flagd):
		j = n-1
	flag = True
	flagdrone = flagd
	while (flag):
		flag = False
		jp = j
		ip = i
		for k in range(j-i):
			a = measure()
			b = measure(d1)
			c = measure(d2)
			if(a == None or b == None):
				return
			if((flagd and (a>b)) or (flagd == False and (a<b))):
				swap(d1)
				flag = True
				j = i+k+1
				
				if(i or k):
					if((flagd and (c>b)) or (flagd == False and (c<b))):
						swap(d2)
			else:
				if(i or k):
					if((flagd and (c>a)) or (flagd == False and (c<a))):
						swap(d2)
						flag = True
			move(d1)
		
		for k in range(jp-j):
			move(d2)
		
		for k in range(j-i):
			a = measure()
			b = measure(d2)
			c = measure(d1)
			if(a == None or b == None):
				return
			if((flagd and (a<b)) or (flagd == False and (a>b))):
				swap(d2)
				flag = True
				i = j-k-1
				
				if(k):
					if((flagd and (c<b)) or (flagd == False and (c>b))):
						swap(d1)
			else:
				if(k):
					if((flagd and (c<a)) or (flagd == False and (c>a))):
						swap(d1)
						flag = True
			move(d2)
		
		for k in range(i-ip):
			move(d1)
		
		if(flagd and flag and flagdrone):#
			def Sort():
				cactusSort(p,n,n-j,n-2-i,False) 
			spawn_drone(Sort)
			flagdrone = False		


		
def cactusminifarm(x,y,drones = 2,num = 999999999999999): # 无人机充足才能用，至少要大于min(x,y)个
	x0 = get_pos_x()
	y0 = get_pos_y()
	def drone_function_1():
		cactusplant2(x)
		cactusSort(True,x)
	
	def drone_function_2():
		cactusSort(False,y)
	
	while (num_items(Items.Cactus)<num):
		set = []
		for n in range(y-1):
			if(drones>1):
				set.append(wantSpawn.spawn_drone_done(drone_function_1))
			else:
				drone_function_1()
				moveToPo.moveToPosition(x0,get_pos_y())
			move(North)
		
		drone_function_1()
		if(y!=get_world_size()):
			for n in range(y-1):
				move(South)
		else:
			move(North)
		
		if(drones>1):
			while(len(set)):
				for a in set:
					if(has_finished(a)):
						set.remove(a)
		
		#moveToPo.moveToPosition(x0,y0)
		
		for n in range(x-1):
			if(drones>1):
				set.append(wantSpawn.spawn_drone_done(drone_function_2))
			else:
				drone_function_2()
				moveToPo.moveToPosition(get_pos_x(),y0)
			move(East)
		
		drone_function_2()
		
		if(drones>1):
			while(len(set)):
				for a in set:
					if(has_finished(a)):
						set.remove(a)
		
		harvest()
		moveToPo.moveToPosition(x0,y0)

#clear()	
#cactusminifarm(get_world_size(),get_world_size(),32,33554432)	
#cactusminifarm(get_world_size(),get_world_size(),32)	