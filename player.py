import pygame


PLAYER_SIZE = (50, 50)
PLAYER_COLOR = (70, 200, 140)
PLAYER_SPEED = 240


class Player:
    def __init__(self, x: float, y: float) -> None:
        self.position = pygame.Vector2(x, y)
        self.rect = pygame.Rect(0, 0, *PLAYER_SIZE)
        self.rect.center = round(x), round(y)

    def set_position(self, x: float, y: float) -> None:
        self.position.update(x, y)
        self.rect.center = round(x), round(y)

    def update(self, dt: float, world_width: int, world_height: int) -> None:
        keys = pygame.key.get_pressed()
        direction = pygame.Vector2(
            int(keys[pygame.K_RIGHT] or keys[pygame.K_d])
            - int(keys[pygame.K_LEFT] or keys[pygame.K_q]),
            int(keys[pygame.K_DOWN] or keys[pygame.K_s])
            - int(keys[pygame.K_UP] or keys[pygame.K_z]),
        )
        if direction.length_squared() > 0:
            direction.normalize_ip()
            self.position += direction * PLAYER_SPEED * dt

        half_width, half_height = self.rect.width / 2, self.rect.height / 2
        self.position.x = max(half_width, min(self.position.x, world_width - half_width))
        self.position.y = max(half_height, min(self.position.y, world_height - half_height))
        self.rect.center = round(self.position.x), round(self.position.y)

    def draw(self, screen: pygame.Surface, camera_x: int, camera_y: int) -> None:
        screen_rect = self.rect.move(-camera_x, -camera_y)
        pygame.draw.rect(screen, PLAYER_COLOR, screen_rect)
