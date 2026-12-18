# ifbeletrica.com.br

Página de entrada das salas de aula do Prof. Lucas Lira (IFB Campus Samambaia).
Página estática (GitHub Pages). Cada sala é um site LMS próprio (Apps Script), criado pela
planilha-modelo e pelo procedimento `NOVA_TURMA.md` do repositório `lfllira/lms-ifb`.

## Arquivos
- `index.html` — a página (versão "arrojada": barras que se abrem, cores do IFB, fundo off-white).
- `turmas.json` — salas, ferramentas e links. **É o único arquivo editado no dia a dia.**
- `img/` — fotos de fundo das barras (JPEG até 1600 px de largura).

## Como atualizar `turmas.json`
- **Sala** (`salas`): `id`, `sigla` (2 letras), `nome`, `turmas`, `componente` (etiqueta da barra aberta),
  `titulo`, `fatos` (até 4 pares `["destaque", "texto"]`), `foto` (`img/arquivo.jpg`) ou `cena`
  (`fachada`, `croqui`, `papel`, `acervo`), `plano` `{ "id", "rotulo" }` e o destino:
  - **sala aberta:** `url` com a URL `/exec` da implantação ativa (botão "Entrar na sala");
  - **sala em preparação:** sem `url`; `material` com o link do conteúdo atual (botão "Material atual").
- **Ferramenta** (`ferramentas`): mesmos campos, mais `status`, `url` e `botao`; `secundario: true` deixa o botão vazado.
- **Turma encerrada:** retirar a sala da lista (o acervo continua no rodapé).
- **Novo semestre:** trocar `semestre` e o `rotulo` do plano. O `plano.id` é o código do curso em
  `lfllira.github.io/PE_IFB` e não muda entre semestres; o link abre `…/PE_IFB/#<id>`.
- A primeira sala da lista abre aberta. Só são aceitos links `https://` e fotos dentro de `img/`.
- Fotos com alunos só com autorização de uso de imagem.

## Domínio
`ifbeletrica.com.br` aponta para o GitHub Pages deste repositório (arquivo `CNAME` e DNS no registro do domínio).

## Marca
`img/marca/`: logo IFB Elétrica (sol vermelho, painel solar verde e cabo com plugue; cores do IFB). Substituiu a prancheta A2 em 17/12/2026; os arquivos `ifb-eletrica-*` são os atuais; os `prancheta-*` têm o mesmo conteúdo e ficam só por compatibilidade. Ícone em SVG e PNG
(512, 192, 180 para Apple, 32 para favicon) e assinatura horizontal (fundo claro e escuro), com o
texto convertido em curvas. `build_logo.py` gera todos os arquivos. Os sites em Apps Script usam
`https://ifbeletrica.com.br/img/marca/ifb-eletrica-icone-192.png` na propriedade `LMS_LOGO_URL` (a URL precisa terminar em .png, sem parâmetros, para o favicon funcionar).
