# ASCII-art-project
Mini projeto de ASCII art em Python, usando Pillow.

Feito para transformar qualquer imagem do seu desejo para um grande arquivo de texto.

## Exemplo

### Imagem original
<img width="1112" height="625" alt="original" src="https://github.com/user-attachments/assets/0c27ec39-9174-4178-976b-bd0dfb2e0019" />


### Resultado em ASCII
<img width="1531" height="861" alt="ascii" src="https://github.com/user-attachments/assets/69ebb35c-9e98-42d7-9619-13f656384a31" />

---

## Como utilizar
- Certifique-se de que o Python e o Pillow estejam funcionando previamente
- Na pasta raiz do projeto, adicione o arquivo da imagem desejada
- No arquivo (app.py), altere a linha 4: 'with Image.open("Cat03.jpg") as im:', e adicione o nome do seu arquivo na função open()
- Se desejar, também altere a linha 41: 'with open("cat.txt", "w") as f:', para alterar o nome do arquivo .txt gerado

---

## Tecnologias
- Python 3
- Pillow (PIL)

