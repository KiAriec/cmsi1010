"""A butterfly landing game, controlled by the user."""

import math
from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 1024, 600
RUNWAY_HEIGHT = 100
RUNWAY_TOP = HEIGHT - RUNWAY_HEIGHT
GROUND_LEVEL = HEIGHT - (RUNWAY_HEIGHT // 2)
RUNWAY_MARK_SPACING = 120
MAX_SPEED = 23
CRUISING_ALTITUDE = 50
MAX_FUEL = 100.0
FUEL_DRAIN_PER_FRAME = 0.01

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Butterfly Landing")
clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 28)
SMALL_FONT = pygame.font.Font(None, 22)


def make_background():
    background = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        blend = y / HEIGHT
        color = (
            int(115 + 90 * blend),
            int(195 + 40 * blend),
            int(245 - 20 * blend),
        )
        pygame.draw.line(background, color, (0, y), (WIDTH, y))

    pygame.draw.polygon(
        background, (125, 185, 155),
        [(0, RUNWAY_TOP), (0, 360), (170, 270), (330, 365),
         (510, 250), (720, 370), (900, 285), (WIDTH, 355),
         (WIDTH, RUNWAY_TOP)],
    )
    pygame.draw.polygon(
        background, (95, 160, 135),
        [(0, RUNWAY_TOP), (0, 420), (180, 335), (360, 425),
         (570, 330), (760, 420), (930, 340), (WIDTH, 400),
         (WIDTH, RUNWAY_TOP)],
    )

    for cloud_x, cloud_y, scale in ((150, 125, 1.0), (440, 175, 0.8),
                                    (770, 110, 1.1)):
        cloud_color = (245, 250, 255)
        pygame.draw.ellipse(
            background, cloud_color,
            (cloud_x, cloud_y, int(90 * scale), int(34 * scale)),
        )
        pygame.draw.ellipse(
            background, cloud_color,
            (cloud_x + int(22 * scale), cloud_y - int(17 * scale),
             int(46 * scale), int(42 * scale)),
        )
        pygame.draw.ellipse(
            background, cloud_color,
            (cloud_x + int(48 * scale), cloud_y - int(8 * scale),
             int(48 * scale), int(37 * scale)),
        )
    return background


def make_butterfly_image():
    image = pygame.Surface((84, 64), pygame.SRCALPHA)
    pygame.draw.ellipse(image, (255, 115, 55), (5, 3, 35, 29))
    pygame.draw.ellipse(image, (245, 75, 145), (44, 3, 35, 29))
    pygame.draw.ellipse(image, (245, 75, 145), (8, 31, 32, 29))
    pygame.draw.ellipse(image, (255, 180, 55), (44, 31, 32, 29))
    pygame.draw.line(image, (65, 45, 50), (22, 32), (63, 32), 5)
    pygame.draw.circle(image, (45, 35, 40), (65, 32), 5)
    pygame.draw.line(image, (45, 35, 40), (66, 29), (76, 19), 2)
    pygame.draw.line(image, (45, 35, 40), (66, 29), (79, 27), 2)
    for spot in ((20, 17), (56, 16), (21, 44), (57, 46)):
        pygame.draw.circle(image, (255, 235, 190), spot, 4)
    return image


BACKGROUND = make_background()
BUTTERFLY_IMAGE = make_butterfly_image()


@dataclass
class Butterfly:
    x: float
    y: float
    state: str = "flying"
    speed: float = MAX_SPEED
    rotation: float = 0
    fuel: float = MAX_FUEL
    end_message: str = ""

    def draw(self):
        image = pygame.transform.rotate(BUTTERFLY_IMAGE,
                                        math.degrees(self.rotation))
        screen.blit(image, image.get_rect(center=(WIDTH // 2, int(self.y))))

    # Down starts descending; Up pulls out or takes off. After landing,
    # Down lowers the butterfly and Return brakes. Right starts it again.

    def move(self):
        if self.state != "stopped":
            self.x += self.speed % RUNWAY_MARK_SPACING

        if self.state in {"flying", "descending", "landing", "rising"}:
            self.fuel = max(0.0, self.fuel - FUEL_DRAIN_PER_FRAME)
            if self.fuel == 0:
                self.state = "crashed"
                self.speed = 0
                self.end_message = "Out of fuel!"
                return

        if self.state == "flying":
            pass
        elif self.state == "descending":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.speed = 0
                self.y = GROUND_LEVEL
                self.end_message = "You landed too late!"
        elif self.state == "landing":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL
        elif self.state == "touching":
            pass
        elif self.state == "down":
            pass
        elif self.state == "braking":
            self.speed = max(0, self.speed - 0.1)
            if self.speed == 0:
                self.state = "stopped"
        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed = min(MAX_SPEED, self.speed + 0.1)
        elif self.state == "rising":
            self.y -= self.speed * 0.1
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


butterfly = Butterfly(0, y=CRUISING_ALTITUDE)


def draw_runway():
    pygame.draw.rect(screen, (53, 58, 68),
                     (0, RUNWAY_TOP, WIDTH, HEIGHT - RUNWAY_TOP))
    pygame.draw.line(screen, (235, 235, 220), (0, RUNWAY_TOP + 7),
                     (WIDTH, RUNWAY_TOP + 7), 3)
    pygame.draw.line(screen, (235, 235, 220), (0, HEIGHT - 7),
                     (WIDTH, HEIGHT - 7), 3)

    offset = int(butterfly.x % RUNWAY_MARK_SPACING)
    for x in range(-RUNWAY_MARK_SPACING, WIDTH + RUNWAY_MARK_SPACING,
                   RUNWAY_MARK_SPACING):
        pygame.draw.rect(screen, (245, 245, 230),
                         (x - offset, GROUND_LEVEL - 4, 55, 8))


def draw_hud():
    fuel_panel = pygame.Surface((260, 100), pygame.SRCALPHA)
    fuel_panel.fill((20, 30, 45, 205))
    screen.blit(fuel_panel, (16, 16))
    screen.blit(FONT.render("FUEL", True, (255, 255, 255)), (30, 27))

    bar_rect = pygame.Rect(30, 62, 210, 18)
    pygame.draw.rect(screen, (75, 80, 90), bar_rect, border_radius=5)
    fuel_ratio = butterfly.fuel / MAX_FUEL
    fuel_color = (55, 210, 105) if fuel_ratio > 0.25 else (235, 70, 65)
    fuel_fill = bar_rect.copy()
    fuel_fill.width = round(bar_rect.width * fuel_ratio)
    if fuel_fill.width:
        pygame.draw.rect(screen, fuel_color, fuel_fill, border_radius=5)
    fuel_text = SMALL_FONT.render(f"{round(butterfly.fuel)}%", True,
                                  (255, 255, 255))
    screen.blit(fuel_text, (195, 28))

    center = (WIDTH - 92, 92)
    radius = 62
    pygame.draw.circle(screen, (20, 30, 45), center, radius)
    pygame.draw.circle(screen, (160, 180, 195), center, radius, 2)
    for tick in range(6):
        angle = math.radians(150 + tick * 48)
        inner = (center[0] + math.cos(angle) * (radius - 13),
                 center[1] + math.sin(angle) * (radius - 13))
        outer = (center[0] + math.cos(angle) * (radius - 5),
                 center[1] + math.sin(angle) * (radius - 5))
        pygame.draw.line(screen, (240, 240, 225), inner, outer, 2)

    speed_ratio = min(1.0, butterfly.speed / MAX_SPEED)
    needle_angle = math.radians(150 + speed_ratio * 240)
    needle_end = (center[0] + math.cos(needle_angle) * (radius - 20),
                  center[1] + math.sin(needle_angle) * (radius - 20))
    pygame.draw.line(screen, (255, 100, 80), center, needle_end, 3)
    pygame.draw.circle(screen, (255, 255, 255), center, 4)
    speed_text = FONT.render(str(round(butterfly.speed)), True,
                             (255, 255, 255))
    screen.blit(speed_text, speed_text.get_rect(
        center=(center[0], center[1] + 20)))
    screen.blit(SMALL_FONT.render("SPEED", True, (255, 255, 255)),
                (center[0] - 25, center[1] + 37))

    if butterfly.state == "crashed":
        message = FONT.render(butterfly.end_message, True, (255, 80, 75))
        screen.blit(message, message.get_rect(center=(WIDTH // 2, 35)))


def draw_scene():
    screen.blit(BACKGROUND, (0, 0))
    draw_runway()
    butterfly.draw()
    draw_hud()
    butterfly.move()
    clock.tick(60)
    pygame.display.flip()

# Plane was changed to butterfly in each state so that it would be a butterfly landing
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN and butterfly.state == "flying":
                butterfly.state == "rising" 
                butterfly.rotation = -0.2
                butterfly.state = "descending"
            elif event.key == pygame.K_UP and butterfly.state == "descending":
                butterfly.rotation = 0.2
                if butterfly.y < GROUND_LEVEL - 100:
                    butterfly.state = "rising"
                else:
                    butterfly.state = "landing"
            elif event.key == pygame.K_DOWN and butterfly.state == "touching":
                butterfly.rotation = 0
                butterfly.state = "down"
            elif event.key == pygame.K_RETURN and butterfly.state == "down":
                butterfly.state = "braking"
            elif event.key == pygame.K_RIGHT and butterfly.state == "stopped":
                butterfly.state = "starting"
            elif event.key == pygame.K_UP and butterfly.state == "starting" \
                    and butterfly.speed == MAX_SPEED:
                butterfly.rotation = 0.1
                butterfly.state = "rising"
    draw_scene()