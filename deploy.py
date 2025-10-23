def tree():
	if get_pos_x() % 2 == get_pos_y() % 2:
		if get_ground_type() != Grounds.Grassland:
			till()
		plant(Entities.Tree)
		return True
	else:
		return False
def carrot():
	if num_items(Items.Hay) >= 4 and num_items(Items.Wood) >= 4:
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Carrot)
		return True
	else:
		return False
def hay():
	if get_ground_type() != Grounds.Grassland:
		till()
	return True
def pumpkin():
	if num_items(Items.Carrot) > 700:
		if get_ground_type() != Grounds.Soil:
			till()
		if get_entity_type() != Entities.Pumpkin:
			plant(Entities.Pumpkin)
		return True
def sunflower():
	if num_items(Items.Carrot) >= 1 and num_items(Items.Power) < 100:
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Sunflower)
		return True
	else:
		return False