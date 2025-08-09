import pygame # type: ignore
import random

pygame.init()

som_batida = [pygame.mixer.Sound("zapzap.wav"),pygame.mixer.Sound("anel.wav"),pygame.mixer.Sound("nSeiONome.wav"),pygame.mixer.Sound("nSeiONome2.wav")]
# Configurações
largura = 600
altura = 400
tamanho_quadrado = 20
velocidade = 10

# Cores
preto = (0, 0, 0)
verde = (0, 255, 0)
vermelho = (255, 0, 0)

# Tela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")

# Fonte
fonte = pygame.font.SysFont("Arial", 25)

def mensagem(texto, cor, x, y):
    tela.blit(fonte.render(texto, True, cor), (x, y))

def jogo():
    x = largura // 2
    y = altura // 2
    x_mudar = 0
    y_mudar = 0

    corpo = []
    comprimento = 1

    comida_x = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
    comida_y = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0

    clock = pygame.time.Clock()
    rodando = True

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and x_mudar == 0:
                    x_mudar = -tamanho_quadrado
                    y_mudar = 0
                elif evento.key == pygame.K_RIGHT and x_mudar == 0:
                    x_mudar = tamanho_quadrado
                    y_mudar = 0
                elif evento.key == pygame.K_UP and y_mudar == 0:
                    y_mudar = -tamanho_quadrado
                    x_mudar = 0
                elif evento.key == pygame.K_DOWN and y_mudar == 0:
                    y_mudar = tamanho_quadrado
                    x_mudar = 0

        # Atualiza posição
        x += x_mudar
        y += y_mudar

        # Se bater na parede → fim do jogo
        if x < 0 or x >= largura or y < 0 or y >= altura:
            rodando = False

        tela.fill(preto)

        # Desenha comida
        pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho_quadrado, tamanho_quadrado])

        # Desenha a cobra
        corpo.append([x, y])
        if len(corpo) > comprimento:
            del corpo[0]
        for parte in corpo:
            pygame.draw.rect(tela, verde, [parte[0], parte[1], tamanho_quadrado, tamanho_quadrado])

        # Se a cobra bater nela mesma
        for parte in corpo[:-1]:
            if parte == [x, y]:
                rodando = False

        # Comer a comida
        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_quadrado) / 20.0) * 20.0
            comida_y = round(random.randrange(0, altura - tamanho_quadrado) / 20.0) * 20.0
            i = random.randint(0,3)
            som_batida[i].play()
            comprimento += 1

        mensagem(f"Pontuação: {comprimento - 1}", (255, 255, 255), 10, 10)

        pygame.display.update()
        clock.tick(velocidade)

    pygame.quit()

jogo()