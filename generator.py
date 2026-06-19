import os
import json
import requests

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

RPG_SYSTEMS = {
    "D&D 5e": {
        "description": "Dungeons & Dragons 5ª Edição",
        "lore": """
        Ambientado nos Reinos Esquecidos (Forgotten Realms), D&D 5e é o sistema de RPG mais popular do mundo.
        O universo inclui raças como humanos, elfos, anões, halflings, tieflings e draconatos.
        As classes incluem Guerreiro, Mago, Ladino, Clérigo, Bardo, Druida, Paladino, Ranger, Feiticeiro e Bruxo.
        Os inimigos variam de goblinoides e mortos-vivos a dragões e demônios do plano infernal.
        Moeda: peças de ouro (PO), prata (PP) e cobre (PC).
        Locais famosos: Neverwinter, Baldur's Gate, Waterdeep, o Underdark.
        """,
        "tone": "épico e clássico de alta fantasia"
    },
    "Pathfinder 2e": {
        "description": "Pathfinder 2ª Edição",
        "lore": """
        Ambientado em Golarion, Pathfinder é um sistema rico em mitologia e política.
        Possui dezenas de raças e classes com grande profundidade mecânica.
        Inimigos únicos como Alghollthus, Dhampirs e criaturas do Darklands.
        Facções como a Sociedade dos Exploradores (Pathfinder Society) e a Inquisição da Igreja de Iomedae.
        Moeda: peças de ouro. Locais: Absalom, Korvosa, Riddleport, as Terras da Lindeza.
        """,
        "tone": "épico com complexidade tática e política"
    },
    "Call of Cthulhu": {
        "description": "Call of Cthulhu",
        "lore": """
        Baseado nas obras de H.P. Lovecraft, ambientado nos anos 1920-1930.
        Os investigadores são humanos comuns enfrentando horrores cósmicos inimagináveis.
        Entidades como Cthulhu, Nyarlathotep, Hastur e Shub-Niggurath existem além da compreensão humana.
        A sanidade dos personagens se deteriora conforme descobrem a verdade sobre o universo.
        Locais: Arkham, Innsmouth, Dunwich, Providence — e dimensões além da realidade.
        """,
        "tone": "sombrio, investigativo e de horror cósmico"
    },
    "Vampiro: A Máscara": {
        "description": "Vampiro: A Máscara (World of Darkness)",
        "lore": """
        Um mundo moderno sombrio onde vampiros (Cainitas) vivem às escondidas entre humanos.
        Clãs como Ventrue, Brujah, Malkavian, Nosferatu, Tremere e Tzimisce cada um com poderes únicos.
        A Camarilla mantém a Máscara — o segredo da existência vampírica.
        Política, traição, amor eterno e a Besta interior são temas centrais.
        Cidades como Nova York, Chicago, Los Angeles e São Paulo são domínios vampíricos.
        """,
        "tone": "noir, político e introspectivo com horror gótico"
    },
    "Tormenta20": {
        "description": "Tormenta20 (RPG brasileiro)",
        "lore": """
        O maior RPG brasileiro, ambientado em Arton — um mundo de alta fantasia ameaçado pela Tormenta,
        uma tempestade de energia maligna que transforma tudo que toca em monstros.
        Raças: humanos, elfos, anões, lefou (seres corrompidos pela Tormenta), minotauros e muito mais.
        Heróis de Arton enfrentam a Tormenta e seus servos, os Fiends.
        Locais: Valkaria (a capital), Deheon, Lamnor, o Reinado, as Ilhas dos Piratas.
        Deuses: Valkaria, Azgher, Thyatis, Megalokk e o panteão completo de Arton.
        """,
        "tone": "épico, brasileiro e com elementos de fantasia tropical"
    },
    "Ordem Paranormal": {
        "description": "Ordem Paranormal",
        "lore": """
        Criado por Cellbit, é um RPG de horror contemporâneo brasileiro.
        Os agentes da Ordem Paranormal investigam e combatem o Outro Lado — uma dimensão de horrores.
        Entidades como os Externos, os Paranormaes e criaturas do Outro Lado ameaçam a realidade.
        Ambientado no Brasil moderno, cidades como São Paulo, Rio de Janeiro e cidades fictícias.
        Os personagens possuem NEX (Nível de Exposição ao Paranormal) que aumenta seus poderes mas os aproxima da loucura.
        """,
        "tone": "tenso, de horror contemporâneo com elementos brasileiros"
    }
}

def generate_dungeon(theme: str, system: str, difficulty: str) -> dict:
    system_info = RPG_SYSTEMS.get(system, RPG_SYSTEMS["D&D 5e"])

    prompt = f"""Você é um Mestre de RPG experiente especializado em {system_info['description']}.
Gere uma dungeon/aventura completa no estilo {system_info['tone']} com o tema: "{theme}".
Dificuldade: {difficulty}

Contexto do sistema e universo:
{system_info['lore']}

Responda APENAS com um JSON válido, sem texto antes ou depois, seguindo EXATAMENTE esta estrutura:

{{
  "titulo": "Nome épico da dungeon",
  "sinopse": "Descrição de 2-3 frases sobre a aventura, no tom do sistema escolhido",
  "missao": {{
    "objetivo_principal": "O que os heróis precisam fazer",
    "gancho": "Como os heróis são recrutados/envolvidos",
    "complicacao": "Um obstáculo ou reviravolha inesperada",
    "recompensa_narrativa": "O que muda no mundo após o sucesso"
  }},
  "mapa": {{
    "nome_local": "Nome do local principal",
    "descricao_geral": "Descrição atmosférica do ambiente em 3-4 frases",
    "areas": [
      {{"nome": "Nome da área 1", "descricao": "Descrição em 2 frases", "perigo": "Armadilha ou ameaça específica"}},
      {{"nome": "Nome da área 2", "descricao": "Descrição em 2 frases", "perigo": "Armadilha ou ameaça específica"}},
      {{"nome": "Nome da área 3", "descricao": "Descrição em 2 frases", "perigo": "Armadilha ou ameaça específica"}},
      {{"nome": "Nome da área 4 (boss room)", "descricao": "Descrição em 2 frases", "perigo": "Confronto final"}}
    ]
  }},
  "personagens": [
    {{
      "nome": "Nome do NPC aliado",
      "tipo": "aliado",
      "raca_classe": "Raça e classe/ocupação coerente com {system}",
      "descricao": "Aparência e personalidade em 2 frases",
      "motivacao": "O que este personagem quer",
      "segredo": "Um segredo que pode ser revelado durante a aventura"
    }},
    {{
      "nome": "Nome do NPC neutro/misterioso",
      "tipo": "neutro",
      "raca_classe": "Raça e classe/ocupação",
      "descricao": "Aparência e personalidade em 2 frases",
      "motivacao": "O que este personagem quer",
      "segredo": "Um segredo relevante para a trama"
    }}
  ],
  "inimigos": [
    {{
      "nome": "Nome do inimigo comum",
      "tipo": "tropa",
      "descricao": "Aparência assustadora em 1-2 frases",
      "habilidade_especial": "Uma habilidade única e temática",
      "fraqueza": "Como derrotá-los mais facilmente",
      "quantidade_sugerida": "Ex: 4-6 por encontro"
    }},
    {{
      "nome": "Nome do inimigo de elite",
      "tipo": "elite",
      "descricao": "Aparência imponente em 1-2 frases",
      "habilidade_especial": "Habilidade poderosa e temática",
      "fraqueza": "Ponto fraco específico",
      "quantidade_sugerida": "Ex: 1-2 por encontro"
    }},
    {{
      "nome": "Nome do chefão (boss)",
      "tipo": "boss",
      "descricao": "Descrição épica e aterrorizante em 2-3 frases",
      "habilidade_especial": "Habilidade devastadora e única",
      "fraqueza": "Como pode ser derrotado",
      "quantidade_sugerida": "1 — encontro final"
    }}
  ],
  "itens": [
    {{
      "nome": "Nome do item comum",
      "tipo": "consumivel",
      "raridade": "Comum",
      "descricao": "Descrição do item e seu efeito",
      "valor": "Valor em moeda do sistema"
    }},
    {{
      "nome": "Nome da arma ou armadura",
      "tipo": "equipamento",
      "raridade": "Incomum",
      "descricao": "Descrição e efeito mecânico sugerido",
      "valor": "Valor em moeda do sistema"
    }},
    {{
      "nome": "Nome do item mágico temático",
      "tipo": "magico",
      "raridade": "Raro",
      "descricao": "Descrição rica e efeito poderoso e temático",
      "valor": "Valor em moeda do sistema"
    }},
    {{
      "nome": "Nome do item lendário",
      "tipo": "lendario",
      "raridade": "Lendário",
      "descricao": "Descrição épica com história e poderes únicos ligados ao tema",
      "valor": "Inestimável"
    }}
  ],
  "dicas_mestre": [
    "Dica 1 de como conduzir esta aventura",
    "Dica 2 sobre como usar os NPCs",
    "Dica 3 sobre como aumentar a tensão",
    "Dica 4 sobre possíveis continuações da aventura"
  ]
}}"""

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "max_tokens": 4000,
        "messages": [
            {
                "role": "system",
                "content": "Você é um Mestre de RPG experiente. Responda SEMPRE apenas com JSON válido, sem texto antes ou depois, sem blocos de código markdown."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=60
        )
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"]

        # Limpa possíveis blocos de código markdown
        text = text.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        if text.endswith("```"):
            text = text.rsplit("```", 1)[0]

        result = json.loads(text.strip())
        result["system"] = system
        result["theme"] = theme
        result["difficulty"] = difficulty
        return result

    except requests.exceptions.RequestException as e:
        return {"error": f"Erro na comunicação com a API: {str(e)}"}
    except json.JSONDecodeError as e:
        return {"error": f"Erro ao processar resposta da IA: {str(e)}"}
    except Exception as e:
        return {"error": f"Erro inesperado: {str(e)}"}
