# We had a customer who required their own proprietary panelization that we couldn't match with the platform.
# The spacing was wrong.
# We decided to make an array of boards in Fab3k and upload that 3x3 panel to the platform as a single "board".
# This script handles the cloning of the placement data.  It currently copies the placement from a single board to create a 3x3 array.



# The separation in x and y directions between boards.  This should be the PCB size + spacing
x_offset = 1590.50
y_offset = 1303.15


def suffix_adder(base_word, suffix):
	a = base_word + "_" + suffix
	#print(a)
	return a

coordinates= [
["A", 0, 0], 
["B", 0, 1], 
["C", 1, 0], 
["D", 1, 1]
]


#Open the csv file.  I need to loop through the whole thing ignoring the header line.	


NewFile = []
NewFile.append("DESIGNATOR,X_LOC,Y_LOC,ROTATION,SIDE,TYPE,X_SIZE,Y_SIZE")

orig_file = open('manipulate_me.csv', 'r')
File = orig_file.readlines()[1:]  #skip the header


for line in File:

	#explode line
	line_list = line.split(",")

	ref_des_orig = line_list[0]
	x_pos_orig = line_list[1]
	y_pos_orig = line_list[2]
	rotation = line_list[3]
	part_type = line_list[4]

	x_size = 50
	y_size = 50


	for name, xoffset_mult, yoffset_mult in ( coordinates):

		ref_des = suffix_adder(ref_des_orig, name)

		x_pos = float(x_pos_orig) + float(x_offset) * xoffset_mult

		y_pos = float(y_pos_orig) + y_offset * yoffset_mult


		#Rebuild list
		new_item = ref_des + "," + str(x_pos) + "," +  str(y_pos) + "," +  str(rotation) + "," +  str(part_type) + "," +  str(x_size) + "," +  str(y_size) 

		NewFile.append(new_item)


#Create a file
file = open('Panelized_Placement.csv', 'w+')


# for line in NewFile:
# 	#add line to these files

with open('Panelized_Placement.csv', 'w') as f:
    for line in NewFile:
        f.write(f"{line}\n")

print ("...")	
print("Script complete")