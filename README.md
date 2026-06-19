# ⚔️ DungeonForge — Gerador de Dungeons com IA

Projeto de Hiperautomação que gera dungeons completas de RPG usando Inteligência Artificial.

## Como rodar localmente

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/dungeonforge.git
cd dungeonforge
```

### 2. Crie um ambiente virtual e instale as dependências
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### 3. Configure a chave da API
Crie um arquivo `.env` na raiz do projeto:
```
ANTHROPIC_API_KEY=sua_chave_aqui
```
> Você pode obter sua chave em: https://console.anthropic.com

### 4. Rode o servidor
```bash
python app.py
```
Acesse: http://localhost:5000

---

## Como subir na Vercel

### 1. Instale a CLI da Vercel
```bash
npm install -g vercel
```

### 2. Faça login
```bash
vercel login
```

### 3. Configure a variável de ambiente na Vercel
No painel da Vercel (vercel.com), vá em:
`Seu Projeto → Settings → Environment Variables`

Adicione:
- **Name:** `ANTHROPIC_API_KEY`
- **Value:** sua chave da API Anthropic

### 4. Faça o deploy
```bash
vercel --prod
```

---

## Sistemas de RPG suportados

- ⚔️ Dungeons & Dragons 5e
- 🗡️ Pathfinder 2e
- 🕯️ Call of Cthulhu
- 🧛 Vampiro: A Máscara
- 🌪️ Tormenta20
- 👁️ Ordem Paranormal

## O que é gerado automaticamente

- 📜 Missão completa (objetivo, gancho, complicação, recompensa)
- 🗺️ Mapa com 4 áreas detalhadas
- 🧙 Personagens (aliados e neutros)
- 💀 Inimigos (tropa, elite e boss)
- 💎 Itens e recompensas (comum ao lendário)
- 📖 Dicas para o Mestre

## Tecnologias

- Python + Flask (backend e servidor web)
- Claude API — Anthropic (IA generativa)
- HTML/CSS/JS puro (frontend)
- Vercel (deploy)
