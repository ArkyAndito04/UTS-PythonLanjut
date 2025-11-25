import pygame
import sys
import time
import os
import math

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zigzag")

clock = pygame.time.Clock()
TARGET_FPS = 60

SOUND_FILE = 'mimi-cucu.mp3'

try:
    if os.path.exists(SOUND_FILE):
        pygame.mixer.music.load(SOUND_FILE)
        pygame.mixer.music.play(-1)
        print(f"Memutar suara: {SOUND_FILE}")
    else:
        print(f"Peringatan: File suara '{SOUND_FILE}' tidak ditemukan. Suara dinonaktifkan.")
except pygame.error as e:
    print(f"Error memuat/memutar suara: {e}")

font = pygame.font.Font(None, 36)
animation_font = pygame.font.Font(None, 30)

num_rows = 20
max_amplitude = 20
zig_zag_speed = 60.0
row_delay = 5

time_elapsed = 0.0

running = True
last_time = time.time()

while running:
    dt = time.time() - last_time
    last_time = time.time()
    
    time_elapsed += dt

    clock.tick(TARGET_FPS)
    current_fps = clock.get_fps()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill((0, 0, 0))
    
    base_offset = 30 
    
    current_indent = 0.0

    for i in range(num_rows):
        input_value = (time_elapsed * zig_zag_speed + i * row_delay) % (2 * max_amplitude)
        
        if input_value <= max_amplitude:
            indent_for_row = input_value
        else:
            indent_for_row = 2 * max_amplitude - input_value

        indent_int = int(round(base_offset + indent_for_row))
        
        if i == 0:
            current_indent = indent_for_row

        animation_text = ' ' * indent_int + '********'

        text_surface = animation_font.render(animation_text, True, (255, 255, 255))
        screen.blit(text_surface, (10, 50 + i * 25))

    fps_text = f"FPS: {current_fps:.2f} | Indent: {current_indent:.2f}"
    fps_surface = font.render(fps_text, True, (255, 255, 0))
    screen.blit(fps_surface, (10, 10))

    pygame.display.flip()

pygame.mixer.music.stop()
pygame.quit()
sys.exit()