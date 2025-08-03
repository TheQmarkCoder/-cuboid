from cube import Cube

def solve_cube(cube):
    if cube.is_solved():
        print("Cube is already solved!")
        return
    print("Solving the cube...")
    
    white_cross(cube)
    white_edges_fix(cube)
    
    print("White cross completed.")
    
def find_edge(cube, color1, color2):
    edges = [
        (('U', (0,1)), ('B', (0,1))),
        (('U', (1,0)), ('L', (0,1))),
        (('U', (1,2)), ('R', (0,1))),
        (('U', (2,1)), ('F', (0,1))),
        (('D', (0,1)), ('F', (2,1))),
        (('D', (1,0)), ('L', (2,1))),
        (('D', (1,2)), ('R', (2,1))),
        (('D', (2,1)), ('B', (2,1))),
        (('F', (1,0)), ('L', (1,2))),
        (('F', (1,2)), ('R', (1,0))),
        (('B', (1,0)), ('R', (1,2))),
        (('B', (1,2)), ('L', (1,0))),
    ]
    for (f1, p1), (f2, p2) in edges:
        c1 = cube.cube[f1][p1[0]][p1[1]]
        c2 = cube.cube[f2][p2[0]][p2[1]]
        if (c1 == color1 and c2 == color2) or (c1 == color2 and c2 == color1):
            return ((f1, p1), (f2, p2))
    return None  # Not found

def find_corner(cube, color1, color2, color3):
    corners = [
        (('U', (0,0)), ('B', (0,0)), ('L', (0,0))),
        (('U', (0,2)), ('L', (0,2)), ('F', (0,0))),
        (('U', (2,2)), ('F', (0,2)), ('R', (0,0))),
        (('U', (2,0)), ('R', (0,2)), ('B', (0,2))),
        (('D', (0,0)), ('F', (2,0)), ('L', (2,2))),
        (('D', (0,2)), ('L', (2,0)), ('B', (2,2))),
        (('D', (2,2)), ('B', (2,0)), ('R', (2,2))),
        (('D', (2,0)), ('R', (2,0)), ('F', (2,2))),
    ]
    for c1, c2, c3 in corners:
        if (cube.cube[c1[0]][c1[1][0]][c1[1][1]] == color1 and
            cube.cube[c2[0]][c2[1][0]][c2[1][1]] == color2 and
            cube.cube[c3[0]][c3[1][0]][c3[1][1]] == color3):
            return (c1, c2, c3)
    return None

def white_cross(cube):
    color_to_face = {'R': 'R', 'B': 'B', 'O': 'L', 'G': 'F'}
    white_colors = ['G', 'R', 'B', 'O']

    for color in white_colors:
            found = find_edge(cube, 'W', color)
            if not found:
                print(f"Edge with white and {color} not found.")
                continue

            (face1, pos1), (face2, pos2) = found
            
            color1 = cube.cube[face1][pos1[0]][pos1[1]]
            color2 = cube.cube[face2][pos2[0]][pos2[1]]
            
            print(f"Found edge: {color1} on {face1} at {pos1}, {color2} on {face2} at {pos2}")

            white_face, white_pos = (face1, pos1) if color1 == 'W' else (face2, pos2)
            side_face, side_pos = (face2, pos2) if color1 == 'W' else (face1, pos1)

            # CASE 1: Already on U face
            if white_face == 'U' or side_face == 'U':
                if white_face == 'U':
                    position = white_pos
                else:
                    position = side_pos
                
                if position == (1,2):
                    cube.do_moves("L U2 B U2")
                    print("L U2 B U2")
                elif position == (0,1):
                    cube.do_moves("B U2 B_ U2")
                    print("B U2 B_ U2")
                elif position == (1,0):
                    cube.move("U_")
                    print("U_")
                
                

            # CASE 2: On D face — rotate D to align side, then insert
            elif white_face == 'D' or side_face == 'D':
                if white_face == 'D':
                    position = white_pos
                else:
                    position = side_pos
                
                if position == (0,1):
                    cube.move("F2")
                    print("F2")
                elif position == (1,0):
                    cube.do_moves("D F2")
                    print("D F2")
                elif position == (1,2):
                    cube.do_moves("D_ F2")
                    print("D_ F2")
                elif position == (2,1):
                    cube.do_moves("D2 F2")
                    print("D2 F2")
                
                
            # CASE 3: Middle layer (F, B, L, R)
            elif white_face == 'F' or side_face == 'F':
                if white_face == 'F':
                    position = white_pos
                else:
                    position = side_pos
                
                if position == (1,0):
                    cube.move("F")
                    print("F")
                elif position == (1,2):
                    cube.move("F_")
                    print("F_")
                
            elif white_face == 'B' or side_face == 'B':
                if white_face == 'B':
                    position = white_pos
                else:
                    position = side_pos
                
                if position == (1,0):
                    cube.do_moves("U2 B U2")
                    print("U2 B U2")
                elif position == (1,2):
                    cube.do_moves("U2 B_ U2")
                    print("U2 B_ U2")
            
            cube.move("U")
            print("moved")
            
            cube.display_cube()

def white_edges_fix(cube):
    white_edges = [(2,1) , (1,2) , (0,1), (1,0)]
    for edge in white_edges:
        top_color = cube.cube['U'][edge[0]][edge[1]]
        print(top_color)
        
        if top_color != 'W':
            
            if top_color == 'R':
                cube.do_moves("R U_ B U")
                print("U_ B_ U R_")
            elif top_color == 'B':
                cube.do_moves("B U_ L U")
                print("U_ L_ U B_")
            elif top_color == 'O':
                cube.do_moves("U_ F_ U L_")
                print("U_ F_ U L_")
            elif top_color == 'G':
                cube.do_moves("F U_ R U")
                print("U_ R_ U F_")
        
        print(cube.cube['U'])
        cube.display_cube()
        

