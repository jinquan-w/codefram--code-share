def spawn_drone_done(g):
	a = spawn_drone(g)
	while( a == None):
		a = spawn_drone(g)
	return a
		