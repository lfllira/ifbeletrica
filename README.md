# ifbeletrica.com.br

Página de entrada das salas de aula do Prof. Lucas Lira (IFB Campus Samambaia).
Página estática (GitHub Pages). Cada sala é um site LMS próprio (Apps Script), criado pela
planilha-modelo e pelo procedimento `NOVA_TURMA.md` do repositório `lfllira/lms-ifb`.

## Arquivos
- `index.html` — a página (visual "prancheta": quadriculado, folhas, polaroides, rotuladora).
- `turmas.json` — componentes, salas e links. **É o único arquivo editado no dia a dia.**

## Como atualizar `turmas.json`
- **Nova sala:** acrescentar em `salas` do componente `{ "nome", "turmas", "url" }`, com a URL `/exec` da implantação ativa da sala.
- **Sala em preparação:** sem `url`; use `material` com o link do conteúdo atual. A folha fica em preto e branco.
- **Turma encerrada:** retirar a sala da lista (o acervo continua no link do rodapé).
- **Novo semestre:** trocar `semestre` e o `rotulo` do plano. O `plano.id` é o código do curso em
  `lfllira.github.io/PE_IFB` e não muda entre semestres; o link abre `…/PE_IFB/#<id>`.
- Só são aceitos links `https://`.

## Domínio
`ifbeletrica.com.br` aponta para o GitHub Pages deste repositório (arquivo `CNAME` e DNS no registro do domínio).

## Ferramentas
Apps de apoio às aulas ficam na lista `ferramentas` de `turmas.json` (nome, descricao, capa, legenda, acesso, detalhe, url). Só links https são exibidos; sem ferramentas válidas, a seção fica oculta.
