import pygame

pygame.init()
pygame.mixer.init()

tela = pygame.display.set_mode((800, 600)) # Abre o jogo em 800 por 600
pygame.display.set_caption("Tiroteio na City")
relogio = pygame.time.Clock() #
from Telas import telamenu
from Jogo import loopjogo

if __name__ == "__main__": #So roda se exeucar o modulo.py
    while True:
        telamenu(tela)
        loopjogo(tela, relogio)