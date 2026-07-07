<h4 align="right"><a href="README.md">English</a> | <strong>Português</strong></h4>

# Position Control with IMU
Controle de Posição com IMU

## Exemplo Hand IMU

Este exemplo demonstra como usar um sensor IMU para detectar a posição da mão (CIMA, BAIXO, LADO) e exibir em tempo real usando uma GUI em Python.

### Firmware (Arduino)

O arquivo `firmware.ino` contém o firmware Arduino para o sensor IMU (LSM6DS3). Ele usa um microcontrolador ESP32-C3 para ler a aceleração no eixo Z a partir do **Módulo Giroscópio Acelerômetro LSM6DS3 (SPI/I2C)** e envia a posição da mão via serial:

- **CIMA (UP)**: Aceleração Z > 0.5
- **BAIXO (DOWN)**: Aceleração Z < -0.5  
- **LADO (SIDE)**: Posição padrão

### Aplicação GUI Python

O diretório `hand-imu/` contém uma aplicação Python que visualiza a posição da mão em tempo real.

#### Instalação

1. Navegue até o diretório hand-imu:
```bash
cd hand-imu
```

2. Instale as dependências necessárias:
```bash
pip install -r requirements.txt
```

#### Uso

1. Atualize a porta serial no `app.py` (linha 8) para corresponder ao seu dispositivo:
```python
PORT = "/dev/cu.usbmodem1101"  # Altere para sua porta
```

2. Execute a aplicação:
```bash
python app.py
```

A aplicação exibirá imagens correspondentes à posição da mão detectada:

#### Exemplos de Posição da Mão

**Posição CIMA (UP):**
<p align="center">
 <img src="hand-imu/up.png" height="200" />
</p>

**Posição BAIXO (DOWN):**
<p align="center">
 <img src="hand-imu/down.png" height="200" />
</p>

**Posição LADO (SIDE):**
<p align="center">
 <img src="hand-imu/side.png" height="200" />
</p>

#### Dependências

- `pyserial` - Comunicação serial com Arduino
- `Pillow` - Processamento de imagens para a GUI
