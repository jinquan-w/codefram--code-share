import moveToPo

def checksafe(x0,y0,x,y,yl,longth):
	wide = get_world_size()
	if(y0%2):
		total = min(yl,y) + abs(x-x0) + y0 * (wide-1) + wide-x0-1
	else:
		total = min(yl,y) + abs(x-x0) + y0 * (wide-1) + x0-1
	if(total > longth):
		return True
	else:
		return False
		
def BonefarmPro(num = 999999999999999):
	clear()
	wide = get_world_size()
	while (num_items(Items.Bone)<num):
		moveToPo.moveToPosition(0,0)
		change_hat(Hats.Dinosaur_Hat)
		longth = 1
		x,y = measure()
		xl = wide-1
		yl = y
		yp = 0
		#quick_print(x,",",y)
		move(East)
		while(longth < wide*wide*3/7):
			while(checksafe(get_pos_x(),get_pos_y(),x,y,yl,longth) == False and get_pos_y() != y):
				if(get_pos_y()%2):
					moveToPo.moveToPosition(1,get_pos_y())
					move(North)
				else:
					moveToPo.moveToPosition(wide-1,get_pos_y())
					move(North)
				yp = get_pos_y()
			
			if(get_pos_y() == y): #盘蛇必经之路上
				moveToPo.moveToPosition(x,y)
				yl = y
				longth +=1
				#quick_print(x,",",y,"盘蛇")
				if(measure() == None):
					break
				x,y = measure()
				continue
			elif(y>yp):  #正常吃
				if(x>0 and get_pos_y() != wide-1):
					moveToPo.moveToPosition(x,get_pos_y())
					if(get_pos_x() != x):
						move(North)
						moveToPo.moveToPosition(x,get_pos_y())
					if(get_pos_y() != y):
						moveToPo.moveToPosition(x,y)
						if(x<xl):
							xl = x
						yl = y
						longth +=1
						#quick_print(x,",",y,"正常1")
						if(measure() == None):
							break
						x,y = measure()
					else: #极特殊情况处理
						if(x<xl):
							xl = x
						yl = y + 1
						longth +=1
						#quick_print(x,",",y,"正常2")
						if(measure() == None):
							break
						x,y = measure()
						move(North)
						if(y == get_pos_y()): #极特殊情况处理
							continue
					if(x>0 and y>get_pos_y()):
						continue
			
			while(x>0 and x<xl and y>yp+1):  #正常吃完向左边盘蛇吃
				moveToPo.moveToPosition(x,get_pos_y())	
				moveToPo.moveToPosition(x,y)
				yl = y
				xl = x
				longth +=1
				#quick_print(x,",",y,"左盘蛇")
				if(measure() == None):
					break
				x,y = measure()
			
			if(x == 0):  #处理苹果出现在x=0
				if(get_pos_x() == 1 and move(North) == False):
					move(West)
				elif(get_pos_x() >= 1 and y>yp):
					if(get_pos_x() > 1):
						move(West)
					moveToPo.moveToPosition(get_pos_x(),y)	
					moveToPo.moveToPosition(x,y)
					yl = y
					longth +=1
					#quick_print(x,",",y,"1处理x=0")
					if(measure() == None):
						break
					x,y = measure()

			
			while(x < get_pos_x() and y == get_pos_y()):
				moveToPo.moveToPosition(x,y)
				yl = y
				longth +=1
				#quick_print(x,",",y,"水平向左回x=0")
				if(measure() == None):
					break
				x,y = measure()
			moveToPo.moveToPosition(0,get_pos_y())
			if(get_pos_x() != 0):
				move(North)
			
			while(x == 0 and y < get_pos_y()): #竖直向下回到(0,0),如果有苹果就吃
				moveToPo.moveToPosition(0,y)
				if(get_pos_x() != 0):
					longth +=1
					#quick_print(x,",",y,"BUG处理")
					if(measure() == None):
						break
					x,y = measure()
					move(North)
					break
				longth +=1
				#quick_print(x,",",y,"竖直向下回0,0")
				if(measure() == None):
					break
				x,y = measure()
			moveToPo.moveToPosition(0,0)
			
			move(East)
			xl = wide-1 #重置最左标记
			yp = 0
			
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

#set_world_size(16)
#BonefarmPro()	
#BonefarmPro(33488928)	