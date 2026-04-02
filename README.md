# 🌸 Portfólio Premium - Francilene

<p align="center">
  <img src="https://img.shields.io/badge/Flask-Python-blue?style=for-the-badge&logo=flask">
  <img src="https://img.shields.io/badge/TailwindCSS-UI-38B2AC?style=for-the-badge&logo=tailwind-css">
  <img src="https://img.shields.io/badge/Status-Em%20Desenvolvimento-pink?style=for-the-badge">
</p>

---

## ✨ Sobre o projeto

Este é um portfólio web moderno desenvolvido com **Flask**, com foco em design elegante, animações suaves e integração automática com o GitHub.

A aplicação exibe seus principais projetos de forma dinâmica, criando uma vitrine profissional e interativa.

---

## 🎯 Funcionalidades

* 🎨 Interface moderna com **TailwindCSS**
* 🌙 Modo escuro com destaque dourado
* 💫 Animações com AOS
* 🧠 Integração com API do GitHub
* 📂 Exibição automática dos repositórios
* 📱 Layout responsivo
* ✨ Estilo visual premium (glassmorphism + fantasy)

---

## 🛠️ Tecnologias

* Python 3
* Flask
* HTML + CSS
* TailwindCSS
* JavaScript
* GitHub API

---

## 📁 Estrutura do projeto

```
portifolio/
│
├── app.py
├── static/
│   ├── perfil.jpeg
│   ├── arandela.png
│   └── cv.pdf
```

---

## ⚙️ Como rodar o projeto

### 🔽 Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPO.git
cd SEU-REPO
```

### 🧪 Crie o ambiente virtual

```bash
python -m venv venv
```

### ▶️ Ative o ambiente

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 📦 Instale as dependências

```bash
pip install flask requests
```

### 🚀 Execute o projeto

```bash
python app.py
```

### 🌐 Acesse no navegador

```
http://127.0.0.1:5000
```

---

## 🔗 Integração com GitHub

O sistema consome automaticamente os repositórios do usuário definido em:

```python
GITHUB_USER = "leninhapires"
```

✔ Filtra apenas repositórios próprios
✔ Ordena por estrelas ⭐
✔ Mostra os 6 principais projetos

---

## 🎨 Personalização

Você pode editar facilmente:

* 👤 Foto → `/static/perfil.jpeg`
* 📄 Currículo → `/static/cv.pdf`
* ✨ Elementos → `/static/arandela.png`
* 🔗 Links sociais → HTML
* 📝 Nome e descrição → seção inicial

---

## 🌟 Destaques visuais

* 💎 Glassmorphism
* ✨ Arandelas animadas
* 🎨 Gradientes suaves
* 🖋️ Fonte elegante (Cinzel)

---

## 🚧 Melhorias futuras

* 🔐 Login com GitHub
* 📊 Dashboard de métricas
* 📝 Blog integrado
* 📬 Formulário de contato
* ☁️ Deploy em cloud

---

## 👩‍💻 Autora

**Francilene de Souza Pires**
🔐 Segurança da Informação | DevOps | Cloud

---

## 📄 Licença

Este projeto está sob a licença MIT.

---

<p align="center">
  Feito com 💖 e muito café ☕
</p>
