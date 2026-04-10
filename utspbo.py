import pygame
import random
import sys

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 650
BLOCK_SIZE = 25
BOARD_WIDTH = 10
BOARD_HEIGHT = 20

BOARD_X = 30
BOARD_Y = 80

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (128, 128, 128)

class Piece:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.shape = self.get_shape()

    def get_shape(self):
        return [[]]

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

    def undo_rotate(self):
        for _ in range(3):
            self.shape = [list(row) for row in zip(*self.shape[::-1])]

    def get_blocks(self):
        blocks = []
        for r, row in enumerate(self.shape):
            for c, cell in enumerate(row):
                if cell == 1:
                    blocks.append((self.x + c, self.y + r))
        return blocks

class IPiece(Piece):
    def get_shape(self):
        return [[1, 1, 1, 1]]

class OPiece(Piece):
    def get_shape(self):
        return [[1, 1],
                [1, 1]]

class TPiece(Piece):
    def get_shape(self):
        return [[0, 1, 0],
                [1, 1, 1]]

class LPiece(Piece):
    def get_shape(self):
        return [[1, 0, 0],
                [1, 1, 1]]

class JPiece(Piece):
    def get_shape(self):
        return [[0, 0, 1],
                [1, 1, 1]]

class SPiece(Piece):
    def get_shape(self):
        return [[0, 1, 1],
                [1, 1, 0]]

class ZPiece(Piece):
    def get_shape(self):
        return [[1, 1, 0],
                [0, 1, 1]]

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris - PBO Inheritance")
        self.clock = pygame.time.Clock()
        self.board = [[0 for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]
        self.score = 0
        self.game_over = False
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.fall_time = 0
        self.fall_speed = 500
        self.font = pygame.font.SysFont("Arial", 24)
        self.font_small = pygame.font.SysFont("Arial", 18)

    def new_piece(self):
        pieces = [IPiece, OPiece, TPiece, LPiece, JPiece, SPiece, ZPiece]
        piece_class = random.choice(pieces)
        start_x = BOARD_WIDTH // 2 - len(piece_class(0, 0, None).get_shape()[0]) // 2
        return piece_class(start_x, 0, self.get_color(piece_class))

    def get_color(self, piece_class):
        colors = {IPiece: CYAN, OPiece: YELLOW, TPiece: PURPLE,
                  LPiece: ORANGE, JPiece: BLUE, SPiece: GREEN, ZPiece: RED}
        return colors.get(piece_class, WHITE)

    def draw_board(self):
        for row in range(BOARD_HEIGHT):
            for col in range(BOARD_WIDTH):
                rect = pygame.Rect(BOARD_X + col * BLOCK_SIZE, BOARD_Y + row * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                if self.board[row][col] != 0:
                    pygame.draw.rect(self.screen, self.board[row][col], rect)
                    pygame.draw.rect(self.screen, BLACK, rect, 1)
                else:
                    pygame.draw.rect(self.screen, GRAY, rect, 1)

    def draw_piece(self, piece):
        for (x, y) in piece.get_blocks():
            if y >= 0:
                rect = pygame.Rect(BOARD_X + x * BLOCK_SIZE, BOARD_Y + y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(self.screen, piece.color, rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)

    def draw_next_piece(self):
        
        label_x = BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20  
        label_y = BOARD_Y
        text = self.font_small.render("Next:", True, BLACK)
        self.screen.blit(text, (label_x, label_y))

        box_x = label_x
        box_y = label_y + 25
        box_size = 100
        pygame.draw.rect(self.screen, BLACK, (box_x, box_y, box_size, box_size), 2)

        shape = self.next_piece.shape
        shape_h = len(shape)
        shape_w = len(shape[0]) if shape_h > 0 else 0
        shape_pixel_w = shape_w * BLOCK_SIZE
        shape_pixel_h = shape_h * BLOCK_SIZE

        offset_x = box_x + (box_size - shape_pixel_w) // 2
        offset_y = box_y + (box_size - shape_pixel_h) // 2

        for r, row in enumerate(shape):
            for c, cell in enumerate(row):
                if cell == 1:
                    rect = pygame.Rect(offset_x + c * BLOCK_SIZE, offset_y + r * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(self.screen, self.next_piece.color, rect)
                    pygame.draw.rect(self.screen, BLACK, rect, 1)

    def draw_score(self):
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 20))

    def draw_game_over(self):
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill(WHITE)
            self.screen.blit(overlay, (0, 0))
            text1 = self.font.render("GAME OVER", True, RED)
            text2 = self.font_small.render("Press R to Restart", True, BLACK)
            text3 = self.font_small.render("Press ESC to Quit", True, BLACK)
            self.screen.blit(text1, (SCREEN_WIDTH//2 - text1.get_width()//2, SCREEN_HEIGHT//2 - 50))
            self.screen.blit(text2, (SCREEN_WIDTH//2 - text2.get_width()//2, SCREEN_HEIGHT//2))
            self.screen.blit(text3, (SCREEN_WIDTH//2 - text3.get_width()//2, SCREEN_HEIGHT//2 + 30))

    def valid_move(self, piece, dx, dy, rotate=False):
        test_piece = piece
        if rotate:
            test_piece.rotate()
        blocks = test_piece.get_blocks()
        if rotate:
            test_piece.undo_rotate()
        for (x, y) in blocks:
            nx, ny = x + dx, y + dy
            if nx < 0 or nx >= BOARD_WIDTH or ny >= BOARD_HEIGHT:
                return False
            if ny >= 0 and self.board[ny][nx] != 0:
                return False
        return True

    def merge_piece(self):
        for (x, y) in self.current_piece.get_blocks():
            if y >= 0:
                self.board[y][x] = self.current_piece.color
        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        if not self.valid_move(self.current_piece, 0, 0):
            self.game_over = True

    def clear_lines(self):
        lines_cleared = 0
        for row in range(BOARD_HEIGHT):
            if all(self.board[row][col] != 0 for col in range(BOARD_WIDTH)):
                del self.board[row]
                self.board.insert(0, [0 for _ in range(BOARD_WIDTH)])
                lines_cleared += 1
        if lines_cleared == 1:
            self.score += 100
        elif lines_cleared == 2:
            self.score += 300
        elif lines_cleared == 3:
            self.score += 500
        elif lines_cleared >= 4:
            self.score += 800

    def drop_piece(self):
        while self.valid_move(self.current_piece, 0, 1):
            self.current_piece.y += 1
        self.merge_piece()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_r:
                        self.__init__()
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                else:
                    if event.key == pygame.K_LEFT:
                        if self.valid_move(self.current_piece, -1, 0):
                            self.current_piece.x -= 1
                    if event.key == pygame.K_RIGHT:
                        if self.valid_move(self.current_piece, 1, 0):
                            self.current_piece.x += 1
                    if event.key == pygame.K_DOWN:
                        if self.valid_move(self.current_piece, 0, 1):
                            self.current_piece.y += 1
                    if event.key == pygame.K_UP:
                        if self.valid_move(self.current_piece, 0, 0, rotate=True):
                            self.current_piece.rotate()
                    if event.key == pygame.K_SPACE:
                        self.drop_piece()

    def update(self):
        if not self.game_over:
            now = pygame.time.get_ticks()
            if now - self.fall_time > self.fall_speed:
                if self.valid_move(self.current_piece, 0, 1):
                    self.current_piece.y += 1
                else:
                    self.merge_piece()
                self.fall_time = now

    def draw(self):
        self.screen.fill(WHITE)
        self.draw_score()
        self.draw_next_piece()
        self.draw_board()
        self.draw_piece(self.current_piece)
        self.draw_game_over()
        pygame.display.flip()

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

if __name__ == "__main__":
    pygame.init()
    game = TetrisGame()
    game.run()