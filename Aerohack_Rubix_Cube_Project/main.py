from collections import Counter
from cube import Cube
from solver import solve_cube


unsolved = {}

def face_input(face,color,center):
    temp = []
    for i in range(3):
        row = input(f"Enter {i+1}'st row of face with {color} center : ").split()
        
        if len(row) != 3:
            print("Row length incorrect! Enter 3 space separated elements.")
            return None
        
        if i == 1 and row[1].lower() != center.lower():
            print(f"Wrong face entered! Try again with {color} colored center.")
            return None
        
        for char in row:
            if char.lower() not in ['w','g','r','b','y','o']:
                print("Invalid color entered! Use only: W, G, R, B, Y, O.")
                return None
        
        temp.append([char.upper() for char in row])
    
    return temp 

def user_input(unsolved):
    
    faces = ['U','D','L','R','F','B']
    colors = ['White','Yellow','Orange','Red','Green','Blue']
    
    for i in range(6):
        face = faces[i]
        color = colors[i]
        center = color[0]
        while True:
            face_data = face_input(face,color,center)
            if face_data:
                unsolved[face] = face_data
                break

def is_valid(unsolved):
    counter = Counter()
    
    for f in unsolved.values():
        for row in f:
            for color in row:
                counter[color.upper()] += 1
    
    return counter


'''while True:
    user_input(unsolved=unsolved)
    color_count = is_valid(unsolved=unsolved)
    if all(c == 9 for c in color_count.values()) and len(color_count) == 6:
        print("Entered cube is valid. Proceeding to solve.")
        break
    else:
        print("Color count in given cube is invalid! Try again with 9 of each color.")
        print("Current color count :")
        print(color_count)'''
        
unsolved = {
    'U': [
        ['G', 'W', 'Y'],
        ['R', 'W', 'Y'],
        ['R', 'O', 'O']
    ],
    'D': [
        ['W', 'B', 'O'],
        ['G', 'Y', 'B'],
        ['Y', 'O', 'G']
    ],
    'L': [
        ['Y', 'W', 'G'],
        ['Y', 'O', 'B'],
        ['O', 'O', 'B']
    ],
    'R': [
        ['W', 'B', 'B'],
        ['R', 'R', 'R'],
        ['W', 'W', 'W']
    ],
    'F': [
        ['Y', 'Y', 'G'],
        ['O', 'G', 'Y'],
        ['R', 'R', 'B']
    ],
    'B': [
        ['R', 'G', 'O'],
        ['G', 'B', 'G'],
        ['R', 'W', 'B']
    ]
}



'''solved = {
    'U': [
        ['W', 'W', 'W'],
        ['W', 'W', 'W'],
        ['W', 'W', 'W']
    ],
    'D': [
        ['Y', 'Y', 'Y'],
        ['Y', 'Y', 'Y'],
        ['Y', 'Y', 'Y']
    ],
    'L': [
        ['O', 'O', 'O'],
        ['O', 'O', 'O'],
        ['O', 'O', 'O']
    ],
    'R': [
        ['R', 'R', 'R'],
        ['R', 'R', 'R'],
        ['R', 'R', 'R']
    ],
    'F': [
        ['G', 'G', 'G'],
        ['G', 'G', 'G'],
        ['G', 'G', 'G']
    ],
    'B': [
        ['B', 'B', 'B'],
        ['B', 'B', 'B'],
        ['B', 'B', 'B']
    ]
}
'''




cube = Cube(unsolved)
cube.display_cube()

solve_cube(cube)

print("dear god please hear the prayers of your dear child")

cube.display_cube()

'''var = "D"

cube.move(var)
print("--------------------")

cube.display_cube()

cube.move(var + '_')

print("--------------------")

cube.display_cube()


print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('DF'))
print(cube.get_edge('FR'))
print(cube.get_edge('BR'))

cube.move('U')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))

cube.move('R')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))
print(cube.get_edge('FR'))
print(cube.get_edge('UR'))
print(cube.get_edge('BR'))
print(cube.get_edge('DR'))

cube.move('R_')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))
print(cube.get_edge('FR'))
print(cube.get_edge('UR'))
print(cube.get_edge('BR'))
print(cube.get_edge('DR'))

cube.move('U_')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))
print(cube.get_edge('FR'))
print(cube.get_edge('UR'))
print(cube.get_edge('BR'))
print(cube.get_edge('DR'))

cube.move('U2')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))
print(cube.get_edge('FR'))
print(cube.get_edge('UR'))
print(cube.get_edge('BR'))
print(cube.get_edge('DR'))

cube.move('U2')
print("--------------------")
print(cube.get_edge('UF'))
print(cube.get_edge('UR'))
print(cube.get_edge('UB'))
print(cube.get_edge('UL'))
print(cube.get_edge('FR'))
print(cube.get_edge('UR'))
print(cube.get_edge('BR'))
print(cube.get_edge('DR'))
'''






    



   