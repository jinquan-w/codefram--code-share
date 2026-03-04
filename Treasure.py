import moveToPo

def TreasureFind():
	Tx, Ty = measure()
	oppo = {North:South, East:West, South:North, West:East}
	move_dir = {North:(0,1), East:(1,0), South:(0,-1), West:(-1,0)}
	pastlist = {}
	past = None
	flag = True
	x = get_pos_x()
	y = get_pos_y()
	while(x != Tx or y !=Ty):
		if(Tx > x):
			if(Ty > y):
				if(Tx-x > Ty-y):
					list1 = [East, North, South, West]
				else:
					list1 = [North, East, West, South]
			else:
				if(Tx-x > y-Ty):
					list1 = [East, South, North, West]
				else:
					list1 = [South, East, West, North]
		else:
			if(Ty > y):
				if(x-Tx > Ty-y):
					list1 = [West, North, South, East]
				else:
					list1 = [North, West, East, South]
			else:
				if(x-Tx > y-Ty):
					list1 = [West, South, North, East]
				else:
					list1 = [South, West, East, North]
		for a in list1:
			if (x+move_dir[a][0], y+move_dir[a][1]) in pastlist:
				continue
			if(move(a)):
				flag = False
				pastlist[(x,y)] = past
				past = a
				break
		if(flag):
			move(oppo[past])
			pastlist[(x,y)] = a
			past = pastlist[(x-move_dir[past][0], y-move_dir[past][1])]
		else:
			flag = True
		
		x = get_pos_x()
		y = get_pos_y()
		
		

def Treasuredig(x,y,a = 5,num = 999999999999999):
	while (num_items(Items.Gold)<num):
		moveToPo.moveToPosition(x,y)
		i = 0
		while(i<100*(a//2 + 1)):
			pass
			i += 1
		plant(Entities.Bush)
		use_item(Items.Weird_Substance, a * 2**(num_unlocked(Unlocks.Mazes) - 1))
		n = 0
		while (n<=300 and (num_items(Items.Gold)<num)):
			TreasureFind()
			if(n == 300):
				harvest()
			else:
				use_item(Items.Weird_Substance, a * 2**(num_unlocked(Unlocks.Mazes) - 1))
			n += 1
			
def Treasuredig_more(drones = 1,num = 999999999999999):
	l = 0 #迷宫边长
	n = 0 #每行几个迷宫
	for i in range(7):
		if(n**2 >= drones):
			l = get_world_size() // n
			break
		n += 1
			
	for x in range(n):
		for y in range(n):
			if(x != n-1 or y != n-1):
				def task():
					
					Treasuredig((n-1-x)*l+l//2,(n-1-y)*l+l//2,l,num)
				spawn_drone(task)
	Treasuredig(l//2,l//2,l,num)
			
			
			
			
			