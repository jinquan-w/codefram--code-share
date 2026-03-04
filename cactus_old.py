

def cactusSort(p,n = 32,i = 0,flagd = True):		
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
		for k in range(n-1-2*i):
			move(d2)
		
	while (i <= n/2):
		flag = False
		for j in range(n-1-2*i):
			a = measure()
			b = measure(d1)
			if(a == None or b == None):
				return
			if((flagd and (a>b)) or (flagd == False and (a<b))):
				swap(d1)
				flag = True
			move(d1)
		for j in range(n-1-2*i):
			a = measure()
			b = measure(d2)
			if(a == None or b == None):
				return
			if((flagd and (a<b)) or (flagd == False and (a>b))):
				swap(d2)
				flag = True
			move(d2)
		if(flag):
			i += 1
			move(d1)
		else:
			break
		if(p and flagd):
			def Sort1():
				cactusSort(True,i,False) 
			spawn_drone(Sort1)
		elif(flagd):
			def Sort2():
				cactusSort(False,i,False)
			spawn_drone(Sort2)


