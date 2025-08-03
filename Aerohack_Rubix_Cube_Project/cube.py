class Cube:
    def __init__(self, input_cube):
        self.cube = {}
        for i in ['U', 'D', 'L', 'R', 'F', 'B']:
            self.cube[i] = [row[:] for row in input_cube[i]]

    def display_cube(self):
        for face, grid in self.cube.items():
            print(f"{face} face:")
            for row in grid:
                print(" ".join(row))
            print()

    def turn_clk(self, face):
        return [list(row) for row in zip(*face[::-1])]

    def turn_anticlk(self, face):
        return [list(row) for row in zip(*face)][::-1]

    def is_solved(self):
        return all(
            all(cell == face[0][0] for row in face for cell in row)
            for face in self.cube.values()
        )

    rotation_map = {
        'U':  [('B', 0, 'row', False), ('R', 0, 'row', False), ('F', 0, 'row', False), ('L', 0, 'row', False)],
        'U_': [('L', 0, 'row', False), ('F', 0, 'row', False), ('R', 0, 'row', False), ('B', 0, 'row', False)],

        'D':  [('F', 2, 'row', False), ('R', 2, 'row', False), ('B', 2, 'row', False), ('L', 2, 'row', False)],
        'D_': [('L', 2, 'row', False), ('B', 2, 'row', False), ('R', 2, 'row', False), ('F', 2, 'row', False)],

        'F':  [('U', 2, 'row', False), ('R', 0, 'col', False), ('D', 0, 'row', True),  ('L', 2, 'col', True)],
        'F_': [('L', 2, 'col', True),  ('D', 0, 'row', True),  ('R', 0, 'col', False), ('U', 2, 'row', False)],

        'B':  [('U', 0, 'row', False), ('L', 0, 'col', True),  ('D', 2, 'row', True),  ('R', 2, 'col', False)],
        'B_': [('R', 2, 'col', False), ('D', 2, 'row', True),  ('L', 0, 'col', True),  ('U', 0, 'row', False)],

        'L':  [('U', 0, 'col', False), ('F', 0, 'col', False), ('D', 0, 'col', False), ('B', 2, 'col', True)],
        'L_': [('B', 2, 'col', True),  ('D', 0, 'col', False), ('F', 0, 'col', False), ('U', 0, 'col', False)],

        'R':  [('U', 2, 'col', False), ('B', 0, 'col', True),  ('D', 2, 'col', False), ('F', 2, 'col', False)],
        'R_': [('F', 2, 'col', False), ('D', 2, 'col', False), ('B', 0, 'col', True),  ('U', 2, 'col', False)]
    }

    def move(self, move):
        face = move[0]
        modifier = move[1:] if len(move) > 1 else ''

        # Rotate the face
        if modifier == '_':
            self.cube[face] = self.turn_anticlk(self.cube[face])
        elif modifier == '2':
            self.cube[face] = self.turn_clk(self.turn_clk(self.cube[face]))
        else:
            self.cube[face] = self.turn_clk(self.cube[face])

        # Apply the edge rotations
        steps = 2 if modifier == '2' else 1
        
        if modifier == '2':
            mapping = self.rotation_map[face]
        else:
            mapping = self.rotation_map[move]  # Always use just the face letter for mapping

        for _ in range(steps):
            temp = []
            for f, idx, typ, rev in mapping:
                if typ == 'row':
                    data = self.cube[f][idx][:]
                    if rev:
                        data.reverse()
                    temp.append(data)
                else:
                    data = [self.cube[f][i][idx] for i in range(3)]
                    if rev:
                        data.reverse()
                    temp.append(data)

            temp = temp[-1:] + temp[:-1]

            for (f, idx, typ, rev), data in zip(mapping, temp):
                if rev:
                    data = data[::-1]
                if typ == 'row':
                    self.cube[f][idx] = data
                else:
                    for i in range(3):
                        self.cube[f][i][idx] = data[i]

    def do_moves(self, sequence):
        moves = sequence.split()
        for move in moves:
                self.move(move)
    
    '''# Replace the rotation_map in your Cube class with this one.
    rotation_map = {
        'U':  [('B', 'row', 0), ('R', 'row', 0), ('F', 'row', 0), ('L', 'row', 0)],
        'D':  [('F', 'row', 2), ('R', 'row', 2), ('B', 'row', 2), ('L', 'row', 2)],
        'F':  [('U', 'row', 2, 'rev'), ('L', 'col', 2), ('D', 'row', 0), ('R', 'col', 0, 'rev')],
        'B':  [('U', 'row', 0), ('R', 'col', 2), ('D', 'row', 2, 'rev'), ('L', 'col', 0, 'rev')],
        'L':  [('U', 'col', 0), ('F', 'col', 0), ('D', 'col', 0), ('B', 'col', 2, 'rev')],
        'R':  [('U', 'col',2, 'rev'), ('B', 'col',0), ('D', 'col',2, 'rev'), ('F', 'col',2)]
    }

    # Replace the move method in your Cube class with this one.
    def move(self, move_str):
        face_char = move_str[0]
        is_double = '2' in move_str
        is_prime = '_' in move_str

        # Determine number of clockwise turns
        turns = 2 if is_double else 3 if is_prime else 1
        
        for _ in range(turns):
            # 1. Rotate the face itself
            self.cube[face_char] = self.turn_clk(self.cube[face_char])

            # 2. Rotate adjacent stickers
            mapping = self.rotation_map[face_char]
            
            # Create a buffer of the pieces to be moved
            buffer = []
            for face_key, type, index, *rev in mapping:
                if type == 'row':
                    piece = self.cube[face_key][index][:]
                else: # col
                    piece = [self.cube[face_key][i][index] for i in range(3)]
                
                if rev:
                    piece.reverse()
                buffer.append(piece)

            # Shift the pieces from the buffer back onto the cube
            # The last piece in the mapping gets the first piece from the buffer
            for i in range(len(mapping)):
                face_key, type, index, *rev = mapping[i]
                piece_to_set = buffer[(i - 1 + len(buffer)) % len(buffer)]
                
                if rev:
                    piece_to_set.reverse()

                if type == 'row':
                    self.cube[face_key][index] = piece_to_set
                else: # col
                    for j in range(3):
                        self.cube[face_key][j][index] = piece_to_set[j]'''

    def get_edge(self, label):
        edge_map = {
            "UF": (('U', (2, 1)), ('F', (0, 1))),
            "UR": (('U', (1, 2)), ('R', (0, 1))),
            "UB": (('U', (0, 1)), ('B', (0, 1))),
            "UL": (('U', (1, 0)), ('L', (0, 1))),
            "DF": (('D', (0, 1)), ('F', (2, 1))),
            "DR": (('D', (1, 2)), ('R', (2, 1))),
            "DB": (('D', (2, 1)), ('B', (2, 1))),
            "DL": (('D', (1, 0)), ('L', (2, 1))),
            "FR": (('F', (1, 2)), ('R', (1, 0))),
            "FL": (('F', (1, 0)), ('L', (1, 2))),
            "BR": (('B', (1, 0)), ('R', (1, 2))),
            "BL": (('B', (1, 2)), ('L', (1, 0))),
        }
        if label not in edge_map:
            raise ValueError(f"Invalid edge label: {label}")
        (f1, p1), (f2, p2) = edge_map[label]
        return {
            f1: self.cube[f1][p1[0]][p1[1]],
            f2: self.cube[f2][p2[0]][p2[1]],
        }

    def get_corner(self, label):
        corner_map = {
            "UFR": (('U', (2, 2)), ('F', (0, 2)), ('R', (0, 0))),
            "URB": (('U', (0, 2)), ('R', (0, 2)), ('B', (0, 0))),
            "UBL": (('U', (0, 0)), ('B', (0, 2)), ('L', (0, 0))),
            "ULF": (('U', (2, 0)), ('L', (0, 2)), ('F', (0, 0))),
            "DFR": (('D', (0, 2)), ('F', (2, 2)), ('R', (2, 0))),
            "DRB": (('D', (2, 2)), ('R', (2, 2)), ('B', (2, 0))),
            "DBL": (('D', (2, 0)), ('B', (2, 2)), ('L', (2, 0))),
            "DLF": (('D', (0, 0)), ('L', (2, 2)), ('F', (2, 0))),
        }
        if label not in corner_map:
            raise ValueError(f"Invalid corner label: {label}")
        (f1, p1), (f2, p2), (f3, p3) = corner_map[label]
        return {
            f1: self.cube[f1][p1[0]][p1[1]],
            f2: self.cube[f2][p2[0]][p2[1]],
            f3: self.cube[f3][p3[0]][p3[1]],
        }

    def get_sticker(self, label):
        if len(label) == 3 and label[1].isdigit() and label[2].isdigit():
            face = label[0]
            row = int(label[1])
            col = int(label[2])
            return self.cube[face][row][col]
       
        elif len(label) in [2, 3]:
            face = label[0]
            if len(label) == 2:
               
                pos_map = {
                    'F': (2, 1), 'B': (0, 1), 'L': (1, 0), 'R': (1, 2),
                    'D': (0, 1), 'U': (2, 1)
                }
                row, col = pos_map.get(label[1], (1, 1))
            else:
                
                corner_map = {
                    'UFR': (2, 2), 'URB': (0, 2), 'UBL': (0, 0), 'ULF': (2, 0),
                    'DFR': (0, 2), 'DRB': (2, 2), 'DBL': (2, 0), 'DLF': (0, 0)
                }
                row, col = corner_map.get(label, (1, 1))
            return self.cube[face][row][col]
        else:
            raise ValueError(f"Invalid sticker label: {label}")

