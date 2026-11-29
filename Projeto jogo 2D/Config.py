import pygame
import os

pygame.init()
pygame.mixer.init()
#Resolução da janela
largura = 800
altura = 600
# Cores (Vermelho, Verde, Azul)
branco = (255, 255, 255)
preto = (15, 15, 20)
azul = (50, 150, 255)
vermelho = (220, 40, 40)
verde = (60, 210, 90)
amarelogta = (245, 195, 50)

def carregarfonte(tam):
    if os.path.exists("assets/fontegta.ttf"):
        return pygame.font.Font("assets/fontegta.ttf", tam)
    return pygame.font.SysFont("impact", tam)
#Fonte do jogo
fontetitulo = carregarfonte(56)
fontesub = carregarfonte(32)
fontetxt = pygame.font.SysFont("arial", 20, bold=True)

def carregarvisual(caminho, w, h, cor, tirarfundo=False):
    if os.path.exists(caminho):
        img = pygame.image.load(caminho).convert()
        if tirarfundo:
            img.set_colorkey(img.get_at((0, 0)))
        return pygame.transform.scale(img, (w, h))
    surf = pygame.Surface((w, h))
    surf.fill(cor)
    return surf

def criarruarreserva():
    if os.path.exists("assets/fundo.png"):
        return pygame.transform.scale(pygame.image.load("assets/fundo.png").convert(), (largura, altura))
    surf = pygame.Surface((largura, altura))
    surf.fill((45, 45, 50))
    pygame.draw.rect(surf, (110, 110, 115), (0, 0, 90, altura))
    pygame.draw.rect(surf, (110, 110, 115), (largura - 90, 0, 90, altura))
    for y in range(0, altura, 100):
        pygame.draw.rect(surf, amarelogta, (largura // 2 - 6, y + 20, 12, 55))
    return surf

def carregarsom(caminho, vol=0.5):
    if os.path.exists(caminho):
        som = pygame.mixer.Sound(caminho)
        som.set_volume(vol)
        return som
    return None
#Imagens carregadas da pasta assets
pngfundo = criarruarreserva()
pngjogador = carregarvisual("assets/jogador.png", 45, 95, azul, tirarfundo=True)
pnginimigo = carregarvisual("assets/inimigo.png", 45, 85, vermelho, tirarfundo=True)
pngtiro = carregarvisual("assets/tiro.png", 12, 30, amarelogta, tirarfundo=True)

somtiro = carregarsom("assets/somtiro.mp3", 0.5)
somponto = carregarsom("assets/somponto.mp3", 0.5)
caminhomusica = "assets/musicafundo.mp3"