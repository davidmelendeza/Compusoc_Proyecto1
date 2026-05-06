# Instrucciones

## WiNDOWS CPU

### Prerequisitos
- Windows
- Python 3.12

### Crear entorno virtual
Usando el cmd:
```
py -3.12 -m venv venv
venv\Scripts\activate.bat
```

### Actualizar instaladores
```
python -m pip install --upgrade pip setuptools wheel
```

### Instalar dependencias 
```
pip install -r requirements.txt
```

### OPCIONAL: Revisar dispositivos con 
Hay varios programas para probar los componentes. Si ejecutas el siguiente comando:
```
python -m app.test_x
```
Cambiando el test por uno de los siguientes:
- test_api (Conexión con deepseek)
- test_mic (Micrófono funcionando)
- test_transcription (transcripción de un audio creado con test_mic)
- test_tts (text to speech)
- test_pipeline (mini ciclo entero)
podrás testear el elemento que querás probar.

### Ejecutar el programa
```
python -m app.main
```

## LINUX GPU (WIP)

### Fast-whisper (Speech to text)
- Instalar el cuda toolkit https://developer.nvidia.com/cuda/toolkit
- En terminal, pip install faster-whisper
### Piper (Text to speech)
- pip install piper-tts
### Silero VAD (Voice activity detection)
- pip install silero-vad

CORRER TODO EN TERMINAL WSL
### Crear entorno virtual
```
python3 -m venv venv_wsl
source venv_wsl/bin/activate 
```

### Actualizar herramientas básicas
```
pip install --upgrade pip setuptools wheel
```

### Instalar dependencias de WSL
```
sudo apt update
sudo apt install -y ffmpeg portaudio19-dev python3-dev
```

### Abrir Visual Studio Code en modo WSL
- Presionar Ctrl + Shift + P
- Seleccione WSL: Connect to WSL

### Seleccionar interprete y entorno
- Presione Ctrl + Shift + P
- Busque Python: Select Interpreter
- Elija el intérprete dentro de venv_wsl
- Ingrese a su entorno con source venv_wsl/bin/activate

### Test de reconocimiento de la GPU
```
python3 -m app.check_gpu
```

### Inicializar el programa
```
python3 -m app.main
```