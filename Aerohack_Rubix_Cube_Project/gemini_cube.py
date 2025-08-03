import copy

class Cube:
    def __init__(self, cube_state=None):
        if cube_state:
            self.cube = copy.deepcopy(cube_state)
        else: # If no state, create a solved one
            self.cube = {
                'U': [['W'] * 3 for _ in range(3)], 'D': [['Y'] * 3 for _ in range(3)],
                'L': [['O'] * 3 for _ in range(3)], 'R': [['R'] * 3 for _ in range(3)],
                'F': [['G'] * 3 for _ in range(3)], 'B': [['B'] * 3 for _ in range(3)],
            }

    def display(self):
        for face, grid in self.cube.items():
            print(f"{face} face:")
            for row in grid:
                print(" ".join(row))
            print()

    def _rotate_face_clk(self, face):
        self.cube[face] = [list(row) for row in zip(*self.cube[face][::-1])]

    def do_moves(self, sequence):
        for move in sequence.split():
            self.move(move)

    def move(self, move_str):
        face = move_str[0]
        is_prime = '_' in move_str
        is_double = '2' in move_str
        
        turns = 3 if is_prime else 2 if is_double else 1

        for _ in range(turns):
            self._rotate_face_clk(face)
            
            # Save current state of adjacent rows/cols
            if face == 'U':
                temp = self.cube['B'][0][:]
                self.cube['B'][0] = self.cube['L'][0][:]
                self.cube['L'][0] = self.cube['F'][0][:]
                self.cube['F'][0] = self.cube['R'][0][:]
                self.cube['R'][0] = temp
            elif face == 'D':
                temp = self.cube['F'][2][:]
                self.cube['F'][2] = self.cube['L'][2][:]
                self.cube['L'][2] = self.cube['B'][2][:]
                self.cube['B'][2] = self.cube['R'][2][:]
                self.cube['R'][2] = temp
            elif face == 'L':
                temp_col = [self.cube['U'][i][0] for i in range(3)]
                for i in range(3): self.cube['U'][i][0] = self.cube['F'][i][0]
                for i in range(3): self.cube['F'][i][0] = self.cube['D'][i][0]
                for i in range(3): self.cube['D'][i][0] = self.cube['B'][2-i][2]
                for i in range(3): self.cube['B'][2-i][2] = temp_col[i]
            elif face == 'R':
                temp_col = [self.cube['U'][i][2] for i in range(3)]
                for i in range(3): self.cube['U'][i][2] = self.cube['B'][2-i][0]
                for i in range(3): self.cube['B'][2-i][0] = self.cube['D'][i][2]
                for i in range(3): self.cube['D'][i][2] = self.cube['F'][i][2]
                for i in range(3): self.cube['F'][i][2] = temp_col[i]
            elif face == 'F':
                temp_row = self.cube['U'][2][:]
                for i in range(3): self.cube['U'][2][i] = self.cube['L'][2-i][2]
                for i in range(3): self.cube['L'][i][2] = self.cube['D'][0][i]
                for i in range(3): self.cube['D'][0][i] = self.cube['R'][2-i][0]
                for i in range(3): self.cube['R'][i][0] = temp_row[i]
            elif face == 'B':
                temp_row = self.cube['U'][0][:]
                for i in range(3): self.cube['U'][0][i] = self.cube['R'][i][2]
                for i in range(3): self.cube['R'][i][2] = self.cube['D'][2][2-i]
                for i in range(3): self.cube['D'][2][i] = self.cube['L'][2-i][0]
                for i in range(3): self.cube['L'][i][0] = temp_row[i]