# DaggerBot

Bot para Discord focado em rolagens tradicionais e no sistema de Dualidade inspirado em Daggerheart.

---

## 📌 Sobre o Projeto

O **DaggerBot** foi criado para facilitar sessões de RPG dentro do Discord, oferecendo comandos rápidos para rolagens de dados comuns e mecânicas especiais de Dualidade.

Desenvolvido em **Python** utilizando a biblioteca `discord.py`.

🔗 Repositório oficial: https://github.com/BrunoJesus6/DaggerBot

---

## ⚙️ Requisitos

Antes de começar, você precisa ter instalado:

- Python 3.11 ou superior
- pip (normalmente já incluso com Python)

---

## 🤖 Configuração do Bot no Discord

Caso ainda não tenha uma aplicação criada, siga o passo a passo abaixo:

1. Acesse o **[Discord Developer Portal](https://discord.com/developers/applications)**.
2. Clique em **New Application** e escolha um nome para o seu bot.
3. No menu lateral esquerdo, acesse a aba **Bot**.
4. Clique em **Reset Token** (ou _Copy_) para gerar e copiar o seu token de acesso.
   > **Nota:** Este token será utilizado no seu arquivo `.env`.
5. Na mesma aba, role até a seção **Privileged Gateway Intents** e ative a opção:
   - [x] **Message Content Intent** (Obrigatório para o bot ler e responder comandos).
6. Clique em **Save Changes** no rodapé da página.

### 🔗 Gerando o Link de Convite

1. No menu lateral, vá em **OAuth2** -> **URL Generator**.
2. Em **Scopes**, selecione:
   - `bot`
   - `applications.commands`
3. Em **Bot Permissions**, marque as permissões recomendadas:
   - `Send Messages`
   - `Read Messages/View Channels`
   - `Embed Links`
   - `Read Message History`
4. Copie a **Generated URL** no final da página, cole em seu navegador e autorize o bot no servidor desejado.

### 🖼️ Identidade Visual

Na pasta de arquivos deste projeto, você encontrará imagens que podem ser enviadas no campo **App Icon** (aba _General Information_) e **Avatar** (aba _Bot_) para personalizar o visual do seu DaggerBot.

## 📥 Instalação

Clone o projeto:

```bash
git clone https://github.com/BrunoJesus6/DaggerBot.git
cd DaggerBot
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 🔐 Configuração do Ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
# Variáveis de ambiente do Discord Bot
DISCORD_TOKEN=seu_token_aqui
```

---

## ▶️ Executando o Bot

```bash
python main.py
```

Se tudo estiver correto, o bot ficará online no Discord.
