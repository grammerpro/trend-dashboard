<div align="center">

# 📈 Trend Dashboard

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)

**A lightweight Flask web dashboard that fetches and displays the latest trending news from an RSS feed — containerized with Docker for one-command deployment.**

[🐛 Report Bug](https://github.com/grammerpro/trend-dashboard/issues) · [💡 Request Feature](https://github.com/grammerpro/trend-dashboard/issues)

</div>

---

## 📋 Table of Contents

- [About](#-about)
- - [Features](#-features)
  - - [Tech Stack](#-tech-stack)
    - - [Getting Started](#-getting-started)
      - - [Project Structure](#-project-structure)
        - - [Usage](#-usage)
          - - [Roadmap](#-roadmap)
            - - [Contributing](#-contributing)
              - - [License](#-license)
               
                - ---

                ## 🔍 About

                Trend Dashboard is a minimal Python/Flask application that pulls the top 5 headlines from CNN's RSS feed and renders them in a clean web interface. It is designed to be simple, self-contained, and easily extendable to support multiple news sources or data feeds.

                ---

                ## ✨ Features

                - 📰 **Live RSS Feed** — Pulls the latest headlines from CNN on every page load
                - - 🐍 **Minimal Flask Backend** — Single-file Python app with no database required
                  - - 🐳 **Docker Support** — Fully containerized; run anywhere with one command
                    - - ⚡ **Zero JS Frameworks** — Lightweight HTML/Jinja2 template rendering
                      - - 🔌 **Extensible** — Drop in any RSS feed URL to change the news source
                       
                        - ---

                        ## 🛠️ Tech Stack

                        | Layer | Technology |
                        |-------|-----------|
                        | Backend | Python 3 · Flask |
                        | RSS Parsing | feedparser |
                        | Templating | Jinja2 (Flask built-in) |
                        | Containerization | Docker |

                        ---

                        ## 🚀 Getting Started

                        ### Option A — Docker (Recommended)

                        ```bash
                        git clone https://github.com/grammerpro/trend-dashboard.git
                        cd trend-dashboard
                        docker build -t trend-dashboard .
                        docker run -p 5000:5000 trend-dashboard
                        ```

                        Open [http://localhost:5000](http://localhost:5000) in your browser.

                        ### Option B — Local Python

                        **Prerequisites:** Python 3.8+

                        ```bash
                        git clone https://github.com/grammerpro/trend-dashboard.git
                        cd trend-dashboard/app
                        pip install -r requirements.txt
                        python app.py
                        ```

                        ---

                        ## 📁 Project Structure

                        ```
                        trend-dashboard/
                        ├── app/
                        │   ├── templates/
                        │   │   └── index.html       # Jinja2 dashboard template
                        │   ├── app.py               # Flask app + RSS fetch logic
                        │   └── requirements.txt     # Python dependencies
                        ├── Dockerfile               # Container configuration
                        └── README.md
                        ```

                        ---

                        ## 🔧 Usage

                        **Changing the news source** — Edit the RSS URL in `app/app.py`:

                        ```python
                        feed = feedparser.parse("https://your-preferred-feed.com/rss")
                        ```

                        **Changing the number of headlines** — Adjust the slice in `fetch_trends()`:

                        ```python
                        entries = feed.entries[:10]  # Show top 10 instead of 5
                        ```

                        ---

                        ## 🗺️ Roadmap

                        - [ ] Support multiple RSS sources with category tabs
                        - [ ] - [ ] Auto-refresh dashboard every 30 minutes (cron / APScheduler)
                        - [ ] - [ ] Add sentiment analysis on headlines
                        - [ ] - [ ] Deploy to Fly.io or Railway
                        - [ ] - [ ] Add search/filter functionality
                       
                        - [ ] ---
                       
                        - [ ] ## 🤝 Contributing
                       
                        - [ ] 1. Fork the repository
                        - [ ] 2. Create a branch: `git checkout -b feature/your-idea`
                        - [ ] 3. Commit your changes and open a Pull Request
                       
                        - [ ] ---
                       
                        - [ ] ## 📄 License & Contact
                       
                        - [ ] Released under the **MIT License**.
                       
                        - [ ] **Vardhan** · [vardhana1209@gmail.com](mailto:vardhana1209@gmail.com) · [github.com/grammerpro](https://github.com/grammerpro)
