### classes dos personagens inimigos e o jogador usa a herança da classe personagem

import pygame
import random
from Config import largura, altura, pngjogador, pnginimigo, pngtiro, somtiro

class Personagem:
    def __init__(self, imagem, x, y, velocidade, direcaotiro):
        self.imagem = imagem
        self.rect = self.imagem.get_rect(center=(x, y))
        self.velocidade = velocidade
        self.direcaotiro = direcaotiro

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

    def atirar(self, listatiros):
        tiro = pngtiro.get_rect(center=self.rect.center)
        listatiros.append({"rect": tiro, "dir": self.direcaotiro})
        if somtiro:
            somtiro.play()


class Jogador(Personagem):
    def __init__(self):
        super().__init__(pngjogador, largura // 2, altura - 50, 8, -1)

    def mover(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidade
        elif teclas[pygame.K_RIGHT] and self.rect.right < largura:
            self.rect.x += self.velocidade


class Inimigo(Personagem):
    def __init__(self, velocidade, offsety=-50):
        xinicial = random.randint(25, largura - 25)
        super().__init__(pnginimigo, xinicial, offsety, velocidade, 1)

    def atualizar(self, listatiros, chancetiro=0.015):
        self.rect.y += self.velocidade
        if 0 < self.rect.y < altura - 150:
            if random.random() < chancetiro:
                self.atirar(listatiros)

    def reposicionar(self):
        xnovo = random.randint(25, largura - 25)
        ynovo = random.randint(-120, -40)
        self.rect.center = (xnovo, ynovo)