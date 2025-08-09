import pygame
import sys
#S
def mostrar_menu():
    largura, altura = 600, 400
    tela = pygame.display.set_mode((largura, altura))
    pygame.display.set_caption("Menu Simples")

    fonte = pygame.font.SysFont("Arial", 40)
    fonte_botao = pygame.font.SysFont("Arial", 30)

    branco = (255, 255, 255)
    preto = (0, 0, 0)
    cinza = (100, 100, 100)
    azul = (0, 120, 255)

    def desenhar_botao(texto, x, y, largura, altura, cor):
        pygame.draw.rect(tela, cor, (x, y, largura, altura))
        texto_render = fonte_botao.render(texto, True, branco)
        texto_rect = texto_render.get_rect(center=(x + largura // 2, y + altura // 2))
        tela.blit(texto_render, texto_rect)

    rodando = True

    botao_jogar = pygame.Rect(largura//2 - 100, altura//2 - 60, 200, 50)
    botao_sair = pygame.Rect(largura//2 - 100, altura//2 + 10, 200, 50)

    while rodando:
        tela.fill(preto)

        titulo = fonte.render("Meu Jogo", True, branco)
        tela.blit(titulo, (largura//2 - titulo.get_width()//2, 50))

        mouse_pos = pygame.mouse.get_pos()

        cor_jogar = azul if botao_jogar.collidepoint(mouse_pos) else cinza
        cor_sair = azul if botao_sair.collidepoint(mouse_pos) else cinza

        desenhar_botao("Jogar", botao_jogar.x, botao_jogar.y, botao_jogar.width, botao_jogar.height, cor_jogar)
        desenhar_botao("Sair", botao_sair.x, botao_sair.y, botao_sair.width, botao_sair.height, cor_sair)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if botao_jogar.collidepoint(evento.pos):
                    return True
                elif botao_sair.collidepoint(evento.pos):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()
