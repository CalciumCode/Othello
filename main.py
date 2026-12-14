from game import Othello
from bot import KMiniMax
import pygame
import time
import asyncio
import sys

async def main():
    WIDTH = 640
    HEIGHT = 640
    CELL_SIZE = 80
    CHIP_RAD = 32
    GAME = Othello()

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    BG_COLOR = (0, 125, 0)
    LINE_COLOR = (0, 0 , 0)
    W_COLOR = (255, 255, 255)
    B_COLOR = (0, 0, 0)

    def draw_board():
        screen.fill(BG_COLOR)
        # Grid lines
        for i in range(1, 8):
            pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), 10)
            pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), 10)

        # Draw X's and O's
        for r in range(8):
            for c in range(8):
                mark = GAME.board[r][c]
                center_x = c * CELL_SIZE + CELL_SIZE // 2
                center_y = r * CELL_SIZE + CELL_SIZE // 2
                if mark == 'W':
                   pygame.draw.circle(screen, W_COLOR, (center_x, center_y), CHIP_RAD)
                elif mark == 'B':
                    pygame.draw.circle(screen, B_COLOR, (center_x, center_y), CHIP_RAD)

    def run():    
        id = 0
        plrs = list(GAME.players)
        running = True

        while running: 
            p = plrs[id]
            lm = Othello.get_legal_moves(GAME.board, p)

            if len(lm) < 1:
                id = (id + 1) % len(plrs)

            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                    if event.type == pygame.K_r:
                        GAME.board = Othello.board
                        p = plrs[0]

                    if event.type == pygame.MOUSEBUTTONDOWN and GAME.players[p] == None:
                        pos = (event.pos[1] // CELL_SIZE, event.pos[0] // CELL_SIZE)
                        for m in lm:
                            #print(m.index)
                            if pos == m.index:
                                Othello.make_move(GAME.board, p, m)
                                id = (id + 1) % len(plrs)
                                break

            if GAME.players[p] != None:
                draw_board()
                pygame.display.flip()

                start_time = time.perf_counter()
                GAME.players[p].chose_move()
                elapsed_ms = (time.perf_counter() - start_time) * 1000

                id = (id + 1) % len(plrs)

            draw_board()
            pygame.display.flip()
            pygame.time.wait(300)
            clock.tick(60)
    
        pygame.quit()
        sys.exit()

    Kmax = KMiniMax('W', GAME)
    GAME.players['B'] = None
    GAME.players[Kmax.key] = Kmax
    run()

asyncio.run(main())