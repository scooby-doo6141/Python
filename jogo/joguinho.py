import pygame
import random
pygame.init()

# Sons
som_batida = [
    pygame.mixer.Sound("zapzap.wav"),
    pygame.mixer.Sound("anel.wav"),
    pygame.mixer.Sound("nSeiONome.wav"),
    pygame.mixer.Sound("nSeiONome2.wav"),
    pygame.mixer.Sound("alimento.wav"),
    pygame.mixer.Sound("gameOver.wav")
]

# Configurações
largura = 600
altura = 200
tamanho_quadrado = 20
velocidade = 10

# Cores
preto = (0, 0, 0)
verde = (0, 255, 0)
azul = (0, 0, 255)
vermelho = (255, 0, 0)
roxo = (255, 0, 255)

# Tela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha - 2 Jogadores")

# Fonte
fonte = pygame.font.SysFont("Arial", 25)
fonte1 = pygame.font.SysFont("Arial", 17)

def sla(mensagem, comida_x, comida_y, tamanho):
    texto = fonte1.render(mensagem, True, (255, 255, 255))  # Cor do texto
    texto_rect = texto.get_rect(center=(comida_x + tamanho / 2, comida_y + tamanho / 2))
    tela.blit(texto, texto_rect)

def mensagem(texto, cor, x, y):
    tela.blit(fonte.render(texto, True, cor), (x, y))

def jogo():
    # Cobra 1
    x = largura // 2
    y = altura // 2
    x_mudar = 0
    y_mudar = 0
    corpo = []
    comprimento = 1

    # Cobra 2
    x1 = largura // 2
    y1 = altura // 2
    x1_mudar = 0
    y1_mudar = 0
    corpo1 = []
    comprimento1 = 1

    # Vidas
    vidas_p1 = 2
    vidas_p2 = 2

    # Comida
    comida_x = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
    comida_y = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0

    comida_x1 = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
    comida_y1 = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0

    rodando = True
    clock = pygame.time.Clock()

    def reset_cobra(jogador):
        nonlocal x, y, x_mudar, y_mudar, corpo, comprimento
        nonlocal x1, y1, x1_mudar, y1_mudar, corpo1, comprimento1
        if jogador == 1:
            x = largura // 2
            y = altura // 2
            x_mudar = 0
            y_mudar = 0
            corpo = []
            comprimento = 1
            

        else:
            x1 = largura // 4
            y1 = altura // 2
            x1_mudar = 0
            y1_mudar = 0
            corpo1 = []
            comprimento1 = 1

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                # Cobra 1 - WASD
                if vidas_p1>0:
                    if (evento.key == pygame.K_LEFT) and x_mudar == 0:
                        x_mudar = -tamanho_quadrado
                        y_mudar = 0
                    elif (evento.key == pygame.K_RIGHT) and x_mudar == 0:
                        x_mudar = tamanho_quadrado
                        y_mudar = 0
                    elif (evento.key == pygame.K_UP) and y_mudar == 0:
                        y_mudar = -tamanho_quadrado
                        x_mudar = 0
                    elif (evento.key == pygame.K_DOWN) and y_mudar == 0:
                        y_mudar = tamanho_quadrado
                        x_mudar = 0

                # Cobra 2 - IJKL (corrigido para IJKL)
                if vidas_p2>0:
                    if (evento.key == pygame.K_a) and x1_mudar == 0:
                        x1_mudar = -tamanho_quadrado
                        y1_mudar = 0
                    elif (evento.key == pygame.K_d) and x1_mudar == 0:
                        x1_mudar = tamanho_quadrado
                        y1_mudar = 0
                    elif (evento.key == pygame.K_w) and y1_mudar == 0:
                        y1_mudar = -tamanho_quadrado
                        x1_mudar = 0
                    elif (evento.key == pygame.K_s) and y1_mudar == 0:
                        y1_mudar = tamanho_quadrado
                        x1_mudar = 0

        # Atualiza posições
        x += x_mudar
        y += y_mudar
        x1 += x1_mudar
        y1 += y1_mudar

        # Colisão com parede - qualquer cobra
        if x < 0 or x >= largura or y < 0 or y >= altura:
            vidas_p1 -= 1
            som_batida[5].play()
            
            reset_cobra(1)

        if x1 < 0 or x1 >= largura or y1 < 0 or y1 >= altura:
            vidas_p2 -= 1
            som_batida[5].play()
            
            reset_cobra(2)

        # Colisão própria
        for parte in corpo[:-1]:
            if parte == [x, y]:
                vidas_p1 -= 1
                som_batida[5].play()
                reset_cobra(1)
                break

        for parte in corpo1[:-1]:
            if parte == [x1, y1]:
                vidas_p2 -= 1
                som_batida[5].play()
                reset_cobra(2)
                break

        # Fim do jogo quando vidas acabarem
        if vidas_p1 <= 0 and vidas_p2 <= 0:
            rodando = False

        tela.fill(preto)

        # Comida
        pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho_quadrado, tamanho_quadrado])
        sla("p1", comida_x, comida_y, tamanho_quadrado)
        pygame.draw.rect(tela, roxo, [comida_x1, comida_y1, tamanho_quadrado, tamanho_quadrado])
        sla("p2", comida_x1, comida_y1, tamanho_quadrado)

        # Cobra 1
        if vidas_p1>0:
            corpo.append([x, y])
            if len(corpo) > comprimento:
                del corpo[0]
            for parte in corpo:
                pygame.draw.rect(tela, verde, [parte[0], parte[1], tamanho_quadrado, tamanho_quadrado])

        # Cobra 2
        if vidas_p2>0:
            corpo1.append([x1, y1])
            if len(corpo1) > comprimento1:
                del corpo1[0]
            for parte in corpo1:
                pygame.draw.rect(tela, azul, [parte[0], parte[1], tamanho_quadrado, tamanho_quadrado])

        # Comer comida
        # p1
        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
            comida_y = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0
            som_batida[4].play()
            comprimento += 1
#
        # p2
        if x1 == comida_x1 and y1 == comida_y1:
            comida_x1 = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
            comida_y1 = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0
            som_batida[4].play()
            comprimento1 += 1

        # Placar
        mensagem(f"P1: {comprimento - 1}  Vidas: {vidas_p1}", (255, 255, 255), 10, 10)
        mensagem(f"P2: {comprimento1 - 1}  Vidas: {vidas_p2}", (255, 255, 255), largura - 200, 10)

        pygame.display.update()
        clock.tick(velocidade)

    pygame.quit()