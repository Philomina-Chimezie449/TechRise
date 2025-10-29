#right triangle
def print_right_triangle(row):
    for i in range(1,row+1):
        print("*"*1)

        #centred pyramid
def print_pyramid(row):
    for i in range (1,row+1):
        spaces=" " *(row-1)
        stars="*" *(2*i-1)
        print(spaces+stars)

        #number pyramid
def number_pyramid(row):
    for i in range(1,row+1):
        for j in range(1,1+1):
            print(j,ends="")
        print()

print("right triangle:")
print_right_triangle(4)

print("\npyramid:")
print_pyramid(3)

print("\nnumberpyramid:")
number_pyramid(3)