import moveToPo

def tryplant(type):
	if(type == Entities.Grass):
		if(get_ground_type() == Grounds.Soil):
			till()
	elif(type == Entities.Carrot):
		if(get_ground_type() == Grounds.Grassland):
			till()
		plant(type)
		if(get_water()<0.5 and num_items(Items.Water) > 2):
			use_item(Items.Water)
	else:
		plant(type)
		if(get_water()<0.8 and num_items(Items.Water) > 2):
			use_item(Items.Water)

def companionplant(x, y, want_type = Items.Carrot, extreme = False, num = 999999999999999, wired = False):
	while ((wired == False and num_items(want_type)<num) or (wired and num_items(Items.Weird_Substance)<num)):
		set = {}
		xl = get_pos_x()
		xr = xl + x - 1
		yd = get_pos_y()
		yu = yd + y - 1
		for n in range(y):
			for m in range(x):
				xn = get_pos_x()
				yn = get_pos_y()
				xm = -1
				ym = -1
				replant = 0
				while((replant<8) and (xm<xl or xm>xr or ym<yd or ym>yu or ((xm,ym) in set) and set[(xm,ym)] != type)):
				#while(xm<xl or xm>xr or ym<yd or ym>yu or ((xm,ym) in set) and set[(xm,ym)] != type):
					harvest()
					if ((xn,yn) in set):
						tryplant(set[(xn,yn)])
						if(extreme):
							if(want_type == Items.Carrot and set[(xn,yn)] != Entities.Carrot):
								replant = 10
								break
							elif(want_type == Items.Hay and set[(xn,yn)] != Entities.Grass):
								replant = 10
								break
							elif(set[(xn,yn)] == Entities.Carrot or set[(xn,yn)] == Entities.Grass):
								replant = 10
								break
										
					else:
						if(want_type == Items.Carrot):
							tryplant(Entities.Carrot)
						elif(want_type == Items.Hay):
							tryplant(Entities.Grass)
						else:
							if((xn+yn)%2):
								tryplant(Entities.Tree)
							else:
								tryplant(Entities.Bush)
					if(wired and (xn+yn)%2 and get_entity_type()!= Entities.Bush):
						if(num_items(Items.Fertilizer)):
							use_item(Items.Fertilizer)
						else:
							use_item(Items.Weird_Substance)
					replant += 1
					if(get_companion() == None):
						replant = 10
						continue
					type, (xm,ym) = get_companion()
				if(replant<8):
					set[(xm,ym)] = type
				if((xn,yn) in set):
					set.pop((xn,yn))
				if(m != x-1):
					if(n%2):
						move(West)
					else:
						move(East)
			if(n != y-1):
				move(North)
			else:
				for r in range(y-1):
					move(South)
					
					
def companionplant_more(x, y, drone, want_type = Items.Carrot, extreme = False, num = 999999999999999, wired = False):
	l = 0
	if(drone == 1):
		companionplant(x,y,want_type,extreme,num,wired)
	else:
		if(y>=12):
			l = x//(drone/2)
			if(l == 1):
				l = 2
				drone = x
			for yl in range(2):
				for xl in range(drone/2):
					if(yl!=0 or xl!=0):
						def task():
							moveToPo.moveToPosition(xl*l,yl*y/2)
							companionplant(l,y/2,want_type,extreme,num,wired)
						spawn_drone(task)
			companionplant(l,y/2,want_type,extreme,num,wired)
		else:
			l = x//(drone)
			for xl in range(drone-1):
				def task():
					moveToPo.moveToPosition((xl+1)*l,0)
					companionplant(l,y,want_type,extreme,num,wired)
				spawn_drone(task)
			companionplant(l,y,want_type,extreme,num,wired)
		
				








