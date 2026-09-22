# ⚔️ DungeonForge — Gerador de Dungeons com IA

> Projeto de Hiperautomação — Faculdade Nova Roma

DungeonForge é uma aplicação web que gera dungeons completas de RPG automaticamente usando Inteligência Artificial. O usuário informa apenas um tema e o sistema cuida do resto.

---

## 🎮 Sistemas de RPG suportados

- ⚔️ Dungeons & Dragons 5e
- 🗡️ Pathfinder 2e
- 🕯️ Call of Cthulhu
- 🧛 Vampiro: A Máscara
- 🌪️ Tormenta20
- 👁️ Ordem Paranormal

---

## 🔧 O que é gerado automaticamente

- 📜 Missão completa (objetivo, gancho, complicação e recompensa)
- 🗺️ Mapa com 4 áreas detalhadas
- 🧙 Personagens (aliados e neutros)
- 💀 Inimigos (tropa, elite e boss)
- 💎 Itens e recompensas (comum ao lendário)
- 📖 Dicas para o Mestre

---

## 🚀 Como rodar localmente

### Pré-requisitos
- Python 3.10+
- Conta gratuita no [Groq](https://console.groq.com)

### Passo a passo

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/dungeonforge.git
cd dungeonforge
```

**2. Crie o ambiente virtual**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Configure a chave da API**

Abra o arquivo `.env` e substitua pela sua chave do Groq:
```
GROQ_API_KEY=gsk_sua_chave_aqui
```

**5. Rode o servidor**
```bash
python app.py
```

Acesse: **http://localhost:5000**

---

## ☁️ Deploy na Vercel

**1. Instale a CLI**
```bash
npm install -g vercel
```

**2. Adicione a chave da API**
```bash
vercel env add GROQ_API_KEY production
```

**3. Faça o deploy**
```bash
vercel --prod
```

---

## 🏗️ Tecnologias

| Tecnologia | Função |
|---|---|
| Python + Flask | Backend e servidor web |
| Groq API (LLaMA 3.3) | IA generativa gratuita |
| HTML / CSS / JS | Interface do usuário |
| Vercel | Hospedagem |

---

## 📁 Estrutura do projeto

```
dungeonforge/
├── app.py              # Servidor Flask
├── generator.py        # Integração com a IA
├── templates/
│   └── index.html      # Interface web
├── requirements.txt    # Dependências
├── vercel.json         # Configuração de deploy
├── .env                # Chave da API (não sobe pro Git)
└── .gitignore
```

---

## 👨‍💻 Autor

Pedro Paulo Ramos de Barros — Ciência da Computação, Faculdade Nova Roma
