import pygame
import random
import os
from Config import *
from Pontuacao import salvarscore
from Telas import desenhartexto, esperartecla, telafim
from Inimigos import Jogador, Inimigo

def loopjogo(tela, relogio):
    jogador = Jogador()
    inimigos = [Inimigo(5)]
    tiros = []

    nivel = 1
    metas = {1: 10, 2: 25, 3: 50}
    velocidades = {1: 5, 2: 7, 3: 9}
    chancestiro = {1: 0.01, 2: 0.02, 3: 0.03}
    pontos = 0
    fundoy = 0

    if os.path.exists(caminhomusica):
        pygame.mixer.music.load(caminhomusica)
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

    while True:
        relogio.tick(60)
        metaatual = metas[nivel]

        if esperartecla([pygame.K_UP]) == pygame.K_UP:
            jogador.atirar(tiros)

        jogador.mover()

        for tiro in tiros.copy():
            tiro["rect"].y += 11 * tiro["dir"]

            if tiro["rect"].bottom < 0 or tiro["rect"].top > altura:
                tiros.remove(tiro)
                continue

            if tiro["dir"] == -1:
                for inimigo in inimigos:
                    if tiro["rect"].colliderect(inimigo.rect):
                        tiros.remove(tiro)
                        inimigo.reposicionar()
                        pontos += 1
                        if somponto:
                            somponto.play()
                        break

            elif tiro["dir"] == 1:
                if tiro["rect"].colliderect(jogador.rect):
                    pygame.mixer.music.stop()
                    salvarscore(pontos, f"Atingido no Nivel {nivel}")
                    return telafim(tela, "Morreu playboy!", vermelho, pontos)

        for inimigo in inimigos:
            inimigo.velocidade = velocidades[nivel]
            inimigo.atualizar(tiros, chancestiro[nivel])

            if inimigo.rect.top > altura:
                inimigo.reposicionar()
                pontos += 1
                if somponto:
                    somponto.play()

            if jogador.rect.colliderect(inimigo.rect):
                pygame.mixer.music.stop()
                salvarscore(pontos, f"Colisao no Nivel {nivel}")
                return telafim(tela, "Morreu playboy!", vermelho, pontos)

        if pontos >= metaatual:
            if nivel < 3:
                nivel += 1
                novoinimigo = Inimigo(velocidades[nivel], random.randint(-200, -60))
                inimigos.append(novoinimigo)
            else:
                pygame.mixer.music.stop()
                salvarscore(pontos, "Vitoria Total (Nivel 3)")
                return telafim(tela, "MISSAO CUMPRIDA!", amarelogta, pontos)

        fundoy += velocidades[nivel]
        if fundoy >= altura:
            fundoy = 0

        tela.blit(pngfundo, (0, fundoy))
        tela.blit(pngfundo, (0, fundoy - altura))

        for tiro in tiros:
            tela.blit(pngtiro, tiro["rect"])
        for inimigo in inimigos:
            inimigo.desenhar(tela)
        jogador.desenhar(tela)

        desenhartexto(tela, f"Nivel ({nivel}) | Pontuacao: {pontos} / {metaatual}", fontesub, amarelogta, 230, 40)
        pygame.display.flip()