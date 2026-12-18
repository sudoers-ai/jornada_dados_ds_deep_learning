# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item depois de ver a evidência. `make status` mostra onde você parou e
`make conferir e=N` confere a etapa N.

### 0) Ambiente e dados

* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] http://localhost:9420 abre o JupyterLab na pasta `notebooks`
* [ ] Rodei o `00_ambiente` inteiro e `make conferir e=0` deu **Etapa 0 conferida**

### 1) A primeira rede

* [ ] Rodei o `01_primeira_rede` inteiro
* [ ] Vi a rede superar o baseline na mesma régua (AP)
* [ ] `make conferir e=1`: **Etapa 1 conferida**

### 2) Sobreajuste

* [ ] Vi a folga treino-validação grande sem regularização
* [ ] Vi a folga diminuir com weight decay e parada antecipada
* [ ] `make conferir e=2`: **Etapa 2 conferida**

### 3) Imagens: uma CNN

* [ ] A CNN superou o baseline nos pixels
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) Texto e embeddings

* [ ] Vi os vizinhos de um comentário serem do mesmo tema
* [ ] `make conferir e=4`: **Etapa 4 conferida**

### 5) Transfer learning

* [ ] A transferência superou o treino do zero (poucos rotulos)
* [ ] `make conferir e=5`: **Etapa 5 conferida**

### 6) Vale o custo?

* [ ] Medi acerto, tempo e tamanho dos dois modelos
* [ ] Registrei a decisão pela regra
* [ ] `make conferir e=6`: **Etapa 6 conferida**
* [ ] `make progresso` mostra **6 de 6**

### 7) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados do Júnior
* [ ] `make conferir c=j1`, `c=j2` e `c=j3`: resolvidos

### Ao fim de cada aula

* [ ] Salvei os notebooks no JupyterLab (`Ctrl + S`)
* [ ] `make derruba` (para o container e **mantem** o seu progresso)
