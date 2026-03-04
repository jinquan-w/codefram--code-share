import moveToPo
import wantSpawn

def checkandharvest(y):
	n = measure()
	
	if(get_entity_type() == None): #防多线程错误
		return True
	
	flag = True #是否是大南瓜
	for i in range(y-1):
		move(North)
		if(n != measure()):
			flag = False
	
	if(flag or get_entity_type() == None):
		harvest()
		for i in range(y-1):
			move(South)
		return True
	
	n = measure()
	flag = True
	for i in range(y-1):
		move(South)
		if(n != measure()):
			flag = False
	if(flag or get_entity_type() == None):
		harvest()
		return True
	return False

def pumpkinplantpro(x,y,num = 999999999999999):
	while (num_items(Items.Pumpkin)<num):
		x0 = get_pos_x()
		y0 = get_pos_y()
		set = []

		for n in range(y):
			for m in range(x):
				set.append((x0+m,y0+n))
				if(get_ground_type() == Grounds.Grassland):
					till()
				plant(Entities.Pumpkin)
				if(get_water()<0.8 and num_items(Items.Water) > 2):
					use_item(Items.Water)
				if(m != x-1):
					if(n%2):
						move(West)
					else:
						move(East)
			if(n != y-1):
				move(North)
			else:
				for i in range(y-1):
					move(South)
		
		for n in range(y):
			for m in range(x):
				if(can_harvest()):
					if(n%2):
						set.remove((x0+x-1-m,y0+n))
					else:
						set.remove((x0+m,y0+n))
					#quick_print(x0+m,",",y0+n)
				else:
					plant(Entities.Pumpkin)
				if(get_water()<0.8 and num_items(Items.Water) > 2):
					use_item(Items.Water)
				if(m != x-1):
					if(n%2):
						move(West)
					else:
						move(East)
			if(n != y-1):
				move(North)
			else:
				for i in range(y-1):
					move(South)
		
		flag = True
		while(len(set) != 0 and flag):
			for (m,n) in set:
				moveToPo.moveToPosition(m,n)
				if(get_entity_type() == None):
					flag = False
				if(can_harvest()):
					set.remove((m,n))
					#quick_print(x0+m,",",y0+n)
				else:
					plant(Entities.Pumpkin)
				if(get_water()<0.8 and num_items(Items.Water) > 2):
					use_item(Items.Water)
		
		moveToPo.moveToPosition(x0,y0)
		while (checkandharvest(y) == False and flag):
			t = 0


def pumpkinplantpro2(x,y,drone = 2,num = 999999999999999): #x,y需是偶数
	if(x>drone):
		l = x//drone
	else:
		drone = x
		l = 1
	y = l*drone
	for i in range(drone-1):
		def task():
			for j in range(l*(i+1)):
				move(East)
			pumpkinplantpro(l,y,num)
		wantSpawn.spawn_drone_done(task)
	pumpkinplantpro(l,y,num)
		