import moveToPo

set_world_size(32)


def checksafe(x,y,longth):
	wide = get_world_size()
	if(y%2):
		total = wide + y * (wide-1) + wide-x-1
	else:
		total = wide + y * (wide-1) + x-1
	if(total > longth):
		return True
	else:
		return False


def bonefarm(num = 999999999999999):
	clear()
	wide = get_world_size()
	while (num_items(Items.Bone)<num):
		moveToPo.moveToPosition(0,0)
		change_hat(Hats.Dinosaur_Hat)
		longth = 1
		x,y = measure()
		#quick_print(x,",",y)
		move(East)
		while (longth< wide*wide*3/7):
			while(checksafe(get_pos_x(),get_pos_y(),longth) == False and get_pos_y() != y):
				if(get_pos_y()%2):
					moveToPo.moveToPosition(1,get_pos_y())
					if(get_pos_x()!=1):
						break
					move(North)
				else:
					moveToPo.moveToPosition(wide-1,get_pos_y())
					if(get_pos_x()!=wide-1):
						break
					move(North)
			moveToPo.moveToPosition(x,get_pos_y())	
			moveToPo.moveToPosition(get_pos_x(),y)
			moveToPo.moveToPosition(x,y)
			x1 = x
			y1 = y
			if(measure() == None) :
				break
			x,y = measure()
			if(x1 == x and y1 == y):
				break
			#quick_print(x,",",y)
			longth +=1
			if(checksafe(get_pos_x(),get_pos_y(),longth) == False or (x>0 and y>get_pos_y() and y != wide-1)):
				continue
			while(x == get_pos_x() and y > get_pos_y()):
				moveToPo.moveToPosition(x,y)
				if(measure() == None) :
					break
				x,y = measure()
				#quick_print(x,",",y)
				longth +=1
			moveToPo.moveToPosition(get_pos_x(),wide-1)
			if(get_pos_y() != wide-1):
				break
				
			while(x < get_pos_x() and y == wide-1):
				moveToPo.moveToPosition(x,y)
				if(measure() == None) :
					break
				x,y = measure()
				#quick_print(x,",",y)
				longth +=1
			moveToPo.moveToPosition(0,wide-1)
			if(get_pos_x() != 0):
				break
	
			while(x == 0 and y < get_pos_y()):
				moveToPo.moveToPosition(x,y)
				if(measure() == None) :
					break
				x,y = measure()
				#quick_print(x,",",y)
				longth +=1
			moveToPo.moveToPosition(0,0)
			if(get_pos_y() != 0):
				break
	
			move(East)
		while True:
			while(get_pos_y() != wide-1):
				if(get_pos_y()%2):
					moveToPo.moveToPosition(1,get_pos_y())
					if(get_pos_x()!=1):
						break
					if(move(North) == False):
						break
				else:
					moveToPo.moveToPosition(wide-1,get_pos_y())
					if(get_pos_x()!=wide-1):
						break
					if(move(North) == False):
						break
			moveToPo.moveToPosition(get_pos_x(),wide-1)
			if(get_pos_y() != wide-1):
				break
				
			moveToPo.moveToPosition(0,wide-1)
			if(get_pos_x() != 0):
				break
	
			moveToPo.moveToPosition(0,0)
			if(get_pos_y() != 0):
				break
	
			if(move(East) == False):
				break
		change_hat(Hats.Straw_Hat)

		
bonefarm()