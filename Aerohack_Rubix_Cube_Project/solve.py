from cube import Cube

def find_piece_location(cube, piece_colors):
    pass

def solve_white_cross(cube):
    
    pass

def solve_first_layer_corners(cube):
    pass

def solve_second_layer_edges(cube):
    pass

def orient_last_layer_cross(cube):
    pass

def permute_last_layer_cross(cube):
    pass

def permute_last_layer_corners(cube):
    pass

def orient_last_layer_corners(cube):
    pass

def right_function(cube, face):
    cube.move(face)
    cube.move("D")
    cube.move(face + '_')
    cube.move("D_")

def left_function(cube, face):
    cube.move(face + '_')
    cube.move("D_")
    cube.move(face)
    cube.move("D")



def solve_cube(cube):
    solve_white_cross(cube)
    solve_first_layer_corners(cube)
    solve_second_layer_edges(cube)
    orient_last_layer_cross(cube)
    permute_last_layer_cross(cube)
    permute_last_layer_corners(cube)
    orient_last_layer_corners(cube)