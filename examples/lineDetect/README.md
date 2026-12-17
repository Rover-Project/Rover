# Script inicial para detecção de linhas 

## Implementação 

- Tecnica de detecção de linhas: Usa transformada de Hough para detectar as linhas 

- Realizar um pré-processamento básico:
    
    - Conversão para escala de cinza.
    - Filtro de passas baixas para amenizar detalhes internos 
    - Detecção de bordas 

- Uso

Dentro da pasta do exemplo:

```bash
cd examples/lineDetect
python main.py
```

Ou, a partir da raiz do repositório:

```bash
python -m examples.lineDetect.main
```