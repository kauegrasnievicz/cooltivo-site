# Site Introduce: pacote para a hospedagem oficial

## O que tem aqui

- `site/` — o site pronto, em HTML estático (sem banco de dados, sem login, sem servidor de aplicação). É o conteúdo que vai na raiz de **https://www.introduce.com.br/**.
- `fonte/` — os scripts em Python que geram as páginas de `site/` (textos, cases, posts, estilos). Servem de referência para manutenção; não precisam ir para o servidor.
- `docs/mapa-redirecionamentos-301.csv` — redirecionamentos 301 das URLs do site atual para as do site novo.

## Como publicar

1. Copiar o conteúdo de `site/` para a raiz do domínio, mantendo a estrutura de pastas (cada página é `pasta/index.html`).
2. Servir com HTTPS. O servidor precisa entregar `index.html` ao acessar uma pasta (ex.: `/blog/` → `/blog/index.html`).
3. Configurar os redirecionamentos 301 do arquivo em `docs/`.
4. Enviar `https://www.introduce.com.br/sitemap.xml` no Google Search Console.

## Ajustes já feitos em relação à versão de teste

- Todos os endereços absolutos (canonical, Open Graph, sitemap, dados estruturados, links internos) apontam para `https://www.introduce.com.br/`. Se o domínio final for sem `www`, trocar `https://www.introduce.com.br` em todos os arquivos.
- A tag `noindex` da versão de teste foi removida. As landing pages de mídia paga (`/lp/`) seguem com `noindex` e bloqueadas no `robots.txt`.

## Segurança

- O site não guarda dados de visitantes. Os formulários abrem o WhatsApp comercial (+55 54 99632-8229) com a mensagem preenchida; nada é enviado para servidor próprio.
- Recursos externos: fontes do Google Fonts, vídeo do case Asun no YouTube e o link wa.me do WhatsApp.
- Sugestões para o servidor: HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` e `Content-Security-Policy` liberando apenas `fonts.googleapis.com`, `fonts.gstatic.com`, `www.youtube-nocookie.com`/`www.youtube.com` e `i.ytimg.com`.

## Pendências de conteúdo

- Formulários: para registrar leads também em CRM (além do WhatsApp), integrar ao RD Station ou similar.
- Evento `conversao` já é enviado ao `dataLayer`, pronto para o Google Tag Manager.
- Logo oficial da San Martin e confirmação do nome Ventisol/Delta Sul na grade de clientes.
