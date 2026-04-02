# app.py — Portfólio Premium 🌸✨

from flask import Flask, render_template_string
import requests

app = Flask(__name__)

GITHUB_USER = "leninhapires"

HTML = """
<!DOCTYPE html>
<html lang="pt-BR" class="">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Portfólio | Francilene </title>

<script src="https://cdn.tailwindcss.com"></script>
<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&display=swap" rel="stylesheet">

<style>
body {
  background: linear-gradient(135deg, #fdf6f0, #fcefee, #f7f3ff);
  color: #5c4b51;
  font-family: 'Segoe UI', sans-serif;
}

html {
  scroll-behavior: smooth;
}

/* NAV */
nav {
  backdrop-filter: blur(10px);
}

/* HERO + ARANDELAS */
.hero {
  position: relative;
  margin-top: 100px;
}

.hero::before,
.hero::after {
  content: "";
  position: absolute;
  top: 10px;
  width: 90px;
  height: 140px;
  background: url('/static/arandela.png') no-repeat center/contain;
  opacity: 0.95;
  z-index: 1;
  pointer-events: none;
  animation: glow 3s ease-in-out infinite alternate;
}

/* esquerda */
.hero::before {
  left: calc(50% - 220px);
}

/* direita */
.hero::after {
  right: calc(50% - 220px);
  transform: scaleX(-1);
}

/* glow mágico */
@keyframes glow {
  from {
    filter: drop-shadow(0 0 5px rgba(255, 215, 0, 0.4));
  }
  to {
    filter: drop-shadow(0 0 20px rgba(255, 215, 0, 0.9));
  }
}

/* RESPONSIVO */
@media (max-width: 640px) {
  .hero::before,
  .hero::after {
    width: 60px;
    height: 100px;
    top: 5px;
  }

  .hero::before {
    left: 10px;
  }

  .hero::after {
    right: 10px;
  }
}

/* CARD PREMIUM */
.card {
  background: rgba(255,255,255,0.4);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(255,255,255,0.3);
  box-shadow: 0 10px 40px rgba(0,0,0,0.1);
  transition: all 0.3s ease;
}
.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 60px rgba(0,0,0,0.15);
}

/* FOTO */
.foto {
  width: 140px;
  height: 200px;
  border-radius: 30%;
  object-fit: cover;
  border: 4px solid #f9c5d1;
}

@media (min-width: 640px) {
  .foto {
    width: 180px;
    height: 250px;
  }
}

/* BOTÕES */
.btn {
  border-radius: 999px;
  padding: 10px 20px;
  width: 100%;
  max-width: 200px;
  text-align: center;
}

.btn-primary { background: #f9c5d1; }
.btn-secondary { background: #cdb4db; }
.btn-tertiary { background: #b5d8ff; }

/* h3 */
.card h3 {
  font-family: 'Cinzel', serif;
  font-weight: 600;
}

/* modo escuro dourado */
.dark .card h3 {
  color: #d4af37;
}

/* TITLE */
.title {
  font-family: 'Cinzel', serif;
  letter-spacing: 1px;
  background: linear-gradient(90deg, #e75480, #7b2cbf);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* DARK MODE */
.dark body {
  background: #1a1720;
  color: white;
}
</style>

<script>
function toggleDark() {
  document.documentElement.classList.toggle('dark')
}
</script>

</head>

<body>

<!-- NAVBAR -->
<nav class="fixed top-0 w-full z-50 bg-white/30 border-b">
  <div class="max-w-6xl mx-auto flex justify-between p-4">
    <h1 class="title">🌸 Francilene</h1>
    <div class="hidden sm:flex gap-4">
      <a href="#">Home</a>
      <a href="#projetos">Projetos</a>
      <a href="#sobre">Sobre</a>
    </div>
  </div>
</nav>

<!-- HERO -->
<section class="hero min-h-screen flex flex-col justify-center items-center text-center pt-20">

<img src="{{ url_for('static', filename='perfil.jpeg') }}" class="foto">

<h1 class="text-3xl sm:text-5xl mt-4 title">Francilene 🐈‍⬛</h1>

<p class="mt-2">ᝰ.ᐟ Segurança | DevOps | Cloud ☕︎</p>

<div class="mt-6 flex flex-col sm:flex-row gap-3">
<a href="#projetos" class="btn btn-primary">Projetos</a>
<a href="/static/cv.pdf" download class="btn btn-secondary">CV</a>
<a href="https://linkedin.com" class="btn btn-tertiary">LinkedIn</a>
<a href="https://instagram.com" class="btn btn-secondary">Instagram</a>
</div>

</section>

<!-- SOBRE -->
<section id="sobre" class="max-w-4xl mx-auto p-4 sm:p-6">
<div class="card p-6">
<h2 class="title text-xl mb-3">Sobre mim</h2>
<p class="text-sm sm:text-base leading-relaxed text-justify">
Profissional em Segurança da Informação com experiência em SAST utilizando Checkmarx, análise de vulnerabilidades e priorização com base em CVSS. Atua com documentação técnica, dashboards de KPIs e ambientes ágeis.

Possui conhecimentos em Linux, Docker, FastAPI, DevOps e cloud (AWS, GCP, Azure), com foco em automação, segurança e melhoria contínua.
</p>
</div>
</section>

<!-- SKILLS -->
<section class="max-w-6xl mx-auto p-4 sm:p-6">
<h2 class="title text-xl text-center mb-6">Skills</h2>

<div class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">

<div class="card p-5 hover:scale-105 transition">
<h3 class="font-bold mb-2">🔐 Segurança</h3>
<ul class="text-sm space-y-1">
<li>Checkmarx (SAST)</li>
<li>Análise de vulnerabilidades</li>
<li>Classificação CVSS</li>
<li>Redução de riscos</li>
</ul>
</div>

<div class="card p-5 hover:scale-105 transition">
<h3 class="font-bold mb-2">📄 Documentação</h3>
<ul class="text-sm space-y-1">
<li>Relatórios técnicos</li>
<li>Descrição de falhas</li>
<li>Mitigações</li>
<li>Padronização</li>
</ul>
</div>

<div class="card p-5 hover:scale-105 transition">
<h3 class="font-bold mb-2">📊 Métricas</h3>
<ul class="text-sm space-y-1">
<li>Dashboards</li>
<li>KPIs</li>
<li>Taxa de correção</li>
<li>Backlog</li>
</ul>
</div>

</div>
</section>

<!-- GITHUB -->
<section id="projetos" class="max-w-6xl mx-auto p-4 sm:p-6">
<h2 class="title text-xl text-center mb-6">GitHub</h2>

<div class="grid sm:grid-cols-2 gap-4">

{% for repo in repos %}
<div class="card p-5">
<h3 class="font-bold">{{ repo.name }}</h3>
<p class="text-sm">{{ repo.language or 'N/A' }} ⭐ {{ repo.stargazers_count }}</p>
<p>{{ repo.description }}</p>
<a href="{{ repo.html_url }}" target="_blank">Ver projeto</a>
</div>
{% endfor %}

</div>
</section>

<footer class="text-center p-6">
ᝰ.ᐟ FRANCILENE DE SOUZA PIRES 2026 ☕︎
</footer>

<button onclick="toggleDark()" class="fixed bottom-5 right-5 btn btn-secondary">
🌙
</button>

<script>
AOS.init({
  duration: 900,
  once: true
});
</script>

</body>
</html>
"""

@app.route('/')
def home():
    try:
        response = requests.get(f"https://api.github.com/users/{GITHUB_USER}/repos")
        data = response.json()

        repos = sorted(
            [repo for repo in data if not repo.get('fork')],
            key=lambda x: x.get('stargazers_count', 0),
            reverse=True
        )[:6]

    except:
        repos = []

    return render_template_string(HTML, repos=repos)

if __name__ == '__main__':
    app.run(debug=True)