import random
import pygame

# Constante pentru dimensiunea ferestrei si a grilei
WINDOW_SIZE = 500
GRID_ROWS = 10
GRID_COLUMNS = 10
CELL_SIZE = WINDOW_SIZE // GRID_ROWS

# Culori si eveniment pentru regenerare automata
BACKGROUND_COLOR = (0, 0, 0)
REGENERATE_EVENT = pygame.USEREVENT + 1
REGENERATE_INTERVAL_MS = 5000


def generate_color_grid() -> list[list[tuple[int, int, int]]]:
    """Genereaza o grila 10x10 cu culori RGB aleatoare."""
    return [
        [
            (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
            )
            for _ in range(GRID_COLUMNS)
        ]
        for _ in range(GRID_ROWS)
    ]


def draw_color_grid(
    screen: pygame.Surface,
    color_grid: list[list[tuple[int, int, int]]],
) -> None:
    """Afiseaza grila de culori in fereastra."""
    screen.fill(BACKGROUND_COLOR)

    for row_index in range(GRID_ROWS):
        for column_index in range(GRID_COLUMNS):
            pygame.draw.rect(
                screen,
                color_grid[row_index][column_index],
                (
                    column_index * CELL_SIZE,
                    row_index * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE,
                ),
            )

    pygame.display.flip()


def main() -> None:
    """Ruleaza aplicatia Pygame."""
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Procedural Color Grid")

    color_grid = generate_color_grid()

    # Seteaza regenerarea automata la fiecare 5 secunde
    pygame.time.set_timer(REGENERATE_EVENT, REGENERATE_INTERVAL_MS)

    is_running = True

    while is_running:
        draw_color_grid(screen, color_grid)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == REGENERATE_EVENT:
                color_grid = generate_color_grid()

    pygame.quit()


if __name__ == "__main__":
    main()