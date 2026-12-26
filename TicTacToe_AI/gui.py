
import pygame
import sys
import time

from board import TicTacToe
import minimax as ai


pygame.init()

# Full-screen setup
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

WIDTH, HEIGHT = screen.get_size()

pygame.display.set_caption("Tic-Tac-Toe AI")

# Colors
BG = (15, 23, 42)
CARD = (30, 41, 59)
WHITE = (255, 255, 255)
BLUE = (56, 189, 248)
GREEN = (74, 222, 128)
RED = (248, 113, 113)
GRAY = (148, 163, 184)
LINE = (71, 85, 105)

# Fonts
title_font = pygame.font.SysFont("arial", 42, bold=True)
normal_font = pygame.font.SysFont("arial", 25)
small_font = pygame.font.SysFont("arial", 19)
symbol_font = pygame.font.SysFont("arial", 90, bold=True)
button_font = pygame.font.SysFont("arial", 25, bold=True)

# Game
game = TicTacToe()

human_score = 0
ai_score = 0
draw_score = 0

last_ai_time = 0
last_ai_states = 0

game_over = False
message = "YOUR TURN - PLAY AS X"

# Board dimensions
CELL_SIZE = min(
    (WIDTH - 100) // 3,
    (HEIGHT - 470) // 3
)

CELL_SIZE = max(70, CELL_SIZE)

BOARD_SIZE = CELL_SIZE * 3

BOARD_X = (WIDTH - BOARD_SIZE) // 2

BOARD_Y = 180 + (
    HEIGHT - 180 - 280 - BOARD_SIZE
) // 2

# Button
button_width = 220
button_height = 55

button_rect = pygame.Rect(
    (WIDTH - button_width) // 2,
    HEIGHT - 85,
    button_width,
    button_height
)


def draw_text(text, font, color, x, y):

    image = font.render(text, True, color)

    rect = image.get_rect(center=(x, y))

    screen.blit(image, rect)


def draw_scoreboard():

    card_width = 180
    card_height = 65
    gap = 25

    total_width = card_width * 3 + gap * 2

    start_x = (WIDTH - total_width) // 2

    scores = [
        ("YOU (X)", human_score, BLUE),
        ("AI (O)", ai_score, GREEN),
        ("DRAWS", draw_score, GRAY)
    ]

    for i, (label, score, color) in enumerate(scores):

        x = start_x + i * (card_width + gap)

        rect = pygame.Rect(
            x, 100, card_width, card_height
        )

        pygame.draw.rect(
            screen, CARD, rect, border_radius=12
        )

        draw_text(
            label, small_font, color,
            x + card_width // 2, 118
        )

        draw_text(
            str(score), normal_font, WHITE,
            x + card_width // 2, 145
        )


def draw_board():

    for row in range(3):

        for col in range(3):

            x = BOARD_X + col * CELL_SIZE
            y = BOARD_Y + row * CELL_SIZE

            rect = pygame.Rect(
                x, y, CELL_SIZE, CELL_SIZE
            )

            pygame.draw.rect(
                screen, CARD, rect, border_radius=8
            )

            pygame.draw.rect(
                screen, LINE, rect, 3, border_radius=8
            )

            index = row * 3 + col

            value = game.board[index]

            if value != " ":

                color = BLUE if value == "X" else GREEN

                draw_text(
                    value,
                    symbol_font,
                    color,
                    x + CELL_SIZE // 2,
                    y + CELL_SIZE // 2
                )


def draw_statistics():

    center = WIDTH // 2

    draw_text(
        "AI Performance",
        normal_font,
        WHITE,
        center,
        HEIGHT - 175
    )

    draw_text(
        "Explored States: " + str(last_ai_states),
        small_font,
        BLUE,
        center - 150,
        HEIGHT - 135
    )

    draw_text(
        "Time: {:.3f} ms".format(last_ai_time),
        small_font,
        GREEN,
        center + 150,
        HEIGHT - 135
    )


def draw_status():

    rect = pygame.Rect(
        WIDTH // 2 - 250,
        HEIGHT - 245,
        500,
        55
    )

    pygame.draw.rect(
        screen, CARD, rect, border_radius=12
    )

    color = WHITE

    if "YOU WIN" in message:
        color = GREEN

    elif "AI WINS" in message:
        color = RED

    draw_text(
        message,
        normal_font,
        color,
        WIDTH // 2,
        HEIGHT - 218
    )


def draw_button():

    mouse_position = pygame.mouse.get_pos()

    color = BLUE

    if button_rect.collidepoint(mouse_position):
        color = (14, 165, 233)

    pygame.draw.rect(
        screen,
        color,
        button_rect,
        border_radius=12
    )

    draw_text(
        "NEW GAME",
        button_font,
        BG,
        button_rect.centerx,
        button_rect.centery
    )


def reset_game():

    global game_over
    global message
    global last_ai_time
    global last_ai_states

    game.reset_board()

    game_over = False

    message = "YOUR TURN - PLAY AS X"

    last_ai_time = 0
    last_ai_states = 0


def check_game_result():

    global game_over
    global message

    global human_score
    global ai_score
    global draw_score

    winner = game.check_winner()

    if winner == "X":

        message = "YOU WIN!"

        human_score += 1
        game_over = True

    elif winner == "O":

        message = "AI WINS!"

        ai_score += 1
        game_over = True

    elif game.check_draw():

        message = "GAME DRAW!"

        draw_score += 1
        game_over = True


def ai_move():

    global message
    global last_ai_time
    global last_ai_states

    message = "AI IS THINKING..."

    start = time.perf_counter()

    ai.alpha_beta_count = 0

    move = ai.best_move_alpha_beta(game.board)

    end = time.perf_counter()

    last_ai_time = (end - start) * 1000

    last_ai_states = ai.alpha_beta_count

    if move is not None:

        game.make_move(move, "O")

    check_game_result()

    if not game_over:
        message = "YOUR TURN - PLAY AS X"


def draw_screen():

    screen.fill(BG)

    draw_text(
        "TIC-TAC-TOE AI",
        title_font,
        WHITE,
        WIDTH // 2,
        45
    )

    draw_scoreboard()

    draw_board()

    draw_status()

    draw_statistics()

    draw_button()

    pygame.display.flip()


# Main game loop
running = True

clock = pygame.time.Clock()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_x, mouse_y = event.pos

                if button_rect.collidepoint(event.pos):

                    reset_game()

                elif not game_over:

                    col = (mouse_x - BOARD_X) // CELL_SIZE
                    row = (mouse_y - BOARD_Y) // CELL_SIZE

                    if 0 <= row < 3 and 0 <= col < 3:

                        position = row * 3 + col + 1

                        if game.make_move(position, "X"):

                            check_game_result()

                            if not game_over:
                                ai_move()

    draw_screen()

    clock.tick(60)


pygame.quit()
sys.exit()
