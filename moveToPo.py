def moveToPosition(x,y):
	xm = get_pos_x() - x
	ym = get_pos_y() - y
	if(xm >= 0):
		for i in range(xm):
			move(West)
	else:
		for i in range(-xm):
			move(East)
	if(ym >= 0):
		for j in range(ym):
			move(South)
	else:
		for j in range(-ym):
			move(North)