import pygame
import sys
from Config import *
from Pontuacao import carregarhistorico


def desenhartexto(tela, texto, fonte, cor, x, y, borda=True):
    if borda:
        sb = fonte.render(texto, True, (0, 0, 0))
        deslocamentos = [(-2, -2), (2, -2), (-2, 2), (2, 2)]
        for dx, dy in deslocamentos:
            tela.blit(sb, sb.get_rect(center=(x + dx, y + dy)))
    surf = fonte.render(texto, True, cor)
    tela.blit(surf, surf.get_rect(center=(x, y)))


def desenharbotao(tela, rect, texto, posmouse, corbase, corhover):
    if rect.collidepoint(posmouse):
        coratual = corhover
    else:
        coratual = corbase
    pygame.draw.rect(tela, coratual, rect, border_radius=12)
    pygame.draw.rect(tela, branco, rect, width=3, border_radius=12)
    desenhartexto(tela, texto, fontesub, branco, rect.centerx, rect.centery)


def esperartecla(teclasvalidas):
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            elif ev.key in teclasvalidas:
                return ev.key
    return None


def telamenu(tela):
    botaojogar = pygame.Rect(largura // 2 - 130, 385, 260, 55)
    botaosair = pygame.Rect(largura // 2 - 130, 455, 260, 55)

    while True:
        posmouse = pygame.mouse.get_pos()

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif ev.key == pygame.K_RETURN:
                    pygame.event.clear()
                    return
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if botaojogar.collidepoint(posmouse):
                    pygame.event.clear()
                    return
                elif botaosair.collidepoint(posmouse):
                    pygame.quit()
                    sys.exit()

        tela.blit(pngfundo, (0, 0))
        desenhartexto(tela, "TIROTEIO NA CITY", fontetitulo, branco, largura // 2, 100)

        desenhartexto(tela, "COMANDOS", fontesub, amarelogta, largura // 2, 185)
        desenhartexto(tela, "Setas Esquerda / Direita - Mover Boneco", fontetxt, branco, largura // 2, 230)
        desenhartexto(tela, "Seta Cima - Atirar", fontetxt, branco, largura // 2, 265)
        desenhartexto(tela, "Missoes: Nivel 1 (10) -> Nivel 2 (25) -> Nivel 3 (50)", fontetxt, verde, largura // 2, 315)

        desenharbotao(tela, botaojogar, "JOGAR", posmouse, (40, 150, 70), verde)
        desenharbotao(tela, botaosair, "SAIR", posmouse, (160, 35, 35), vermelho)

        pygame.display.flip()


def telafim(tela, titulo, cor, pontos):
    historico = carregarhistorico()
    ultimas = historico[-5:]
    botaoreiniciar = pygame.Rect(largura // 2 - 220, 480, 200, 50)
    botaosair = pygame.Rect(largura // 2 + 20, 480, 200, 50)

    while True:
        posmouse = pygame.mouse.get_pos()

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif ev.key == pygame.K_r:
                    pygame.event.clear()
                    return
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if botaoreiniciar.collidepoint(posmouse):
                    pygame.event.clear()
                    return
                elif botaosair.collidepoint(posmouse):
                    pygame.quit()
                    sys.exit()

        tela.fill(preto)
        desenhartexto(tela, titulo, fontetitulo, cor, largura // 2, 90)
        desenhartexto(tela, f"Pontuacao final: {pontos}", fontesub, branco, largura // 2, 160)
        desenhartexto(tela, "HISTORICO DE RODADAS:", fontetxt, amarelogta, largura // 2, 230)

        posicaoy = 270
        for reg in ultimas:
            desenhartexto(tela, reg, fontetxt, branco, largura // 2, posicaoy, borda=False)
            posicaoy += 28

        desenharbotao(tela, botaoreiniciar, "JOGAR NOVAMENTE", posmouse, (40, 150, 70), verde)
        desenharbotao(tela, botaosair, "SAIR", posmouse, (160, 35, 35), vermelho)
        pygame.display.flip()
