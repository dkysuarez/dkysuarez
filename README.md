<!-- ═══════════════════════════ HEADER ═══════════════════════════ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,45:1F6FEB,100:A855F7&height=220&section=header&text=Ali%20Su%C3%A1rez%20Gonz%C3%A1lez&fontSize=44&fontColor=FFFFFF&fontAlignY=36&animation=fadeIn&desc=Data%20%26%20AI%20Engineer%20%E2%80%A2%20I%20solve%20problems%20first%2C%20I%20write%20code%20second&descAlignY=58&descSize=17" width="100%" alt="Ali Suárez González — Data & AI Engineer"/>
</p>

<p align="center">
  <a href="https://github.com/dkysuarez">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=00D9FF&center=true&vCenter=true&width=720&lines=Building+data+platforms+on+Azure+%26+Microsoft+Fabric;Turning+raw+data+into+decisions+with+Power+BI+%2B+DAX;Putting+AI+agents+safely+on+top+of+business+data;Python+%E2%80%A2+SQL+%E2%80%A2+Spark+%E2%80%A2+Kafka+%E2%80%A2+Airflow" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/alisuarezgonzalez"><img src="https://img.shields.io/badge/LinkedIn-alisuarezgonzalez-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <img src="https://img.shields.io/badge/Focus-Data%20%26%20AI%20Engineering-A855F7?style=for-the-badge" alt="Focus"/>
  <img src="https://img.shields.io/badge/Open%20to-Remote%20projects-00D9FF?style=for-the-badge&labelColor=0D1117" alt="Open to remote projects"/>
  <img src="https://komarev.com/ghpvc/?username=dkysuarez&style=for-the-badge&color=1F6FEB&label=PROFILE+VIEWS" alt="Profile views"/>
</p>

---

## About me

```python
from dataclasses import dataclass, field

@dataclass
class Ali:
    alias: str = "Dky"
    role: str = "Data & AI Engineer @ SOAINT"
    industries: list = field(default_factory=lambda: ["Insurance", "Retail", "Consulting"])
    daily_stack: list = field(default_factory=lambda: [
        "Azure Data Factory", "SQL Server", "Microsoft Fabric", "Power BI + DAX", "Python",
    ])
    learning_now: list = field(default_factory=lambda: ["Apache Spark", "Kafka", "Airflow", "AI agents"])
    principle: str = "If I say it, I deliver it."

    def how_i_work(self) -> str:
        return "Understand the problem → design the data → automate it → make it trustworthy."

    def origin_story(self) -> str:
        return "Started in 2016 repairing electronics: behind every problem there's a person waiting."
```

- I build **end-to-end data pipelines**: orchestration in ADF, business logic in SQL stored procedures, lakehouse layers in Fabric.
- I design **Power BI models** that actually scale: star schemas, clean DAX, metrics people trust.
- I'm focused on **AI over real business data**: conversational analytics, RAG, and the security layer nobody wants to skip.
- Clients first: I'd rather explain the plan before writing a single line than fix a wrong solution later.

---

## How I build data platforms

```mermaid
flowchart LR
    A[(ERP / CRM / Files / APIs)] -->|Ingest| B[Azure Data Factory]
    B --> C[Bronze<br/>raw]
    C -->|Clean & validate| D[Silver<br/>conformed]
    D -->|Business rules<br/>SQL / PySpark| E[Gold<br/>models]
    E --> F[Power BI<br/>semantic model + DAX]
    E --> G[AI agents<br/>NL → insights]
    G -.->|Guardrails · roles · audit| E

    style B fill:#1F6FEB,stroke:#58A6FF,color:#fff
    style C fill:#6E4A2E,stroke:#CD7F32,color:#fff
    style D fill:#4B5563,stroke:#C0C0C0,color:#fff
    style E fill:#7A5C00,stroke:#FFD700,color:#fff
    style F fill:#0D1117,stroke:#F2C811,color:#fff
    style G fill:#0D1117,stroke:#A855F7,color:#fff
```

---

## Tech stack

<table>
  <tr>
    <td align="center" width="170"><b>Languages</b></td>
    <td><img src="https://skillicons.dev/icons?i=py,java,js,ts,bash&theme=dark" alt="Languages"/></td>
  </tr>
  <tr>
    <td align="center"><b>Data Engineering</b></td>
    <td>
      <img src="https://img.shields.io/badge/Azure%20Data%20Factory-0078D4?style=flat-square&logoColor=white" alt="Azure Data Factory"/>
      <img src="https://img.shields.io/badge/Microsoft%20Fabric-117865?style=flat-square" alt="Microsoft Fabric"/>
      <img src="https://img.shields.io/badge/SQL%20Server-CC2927?style=flat-square" alt="SQL Server"/>
      <img src="https://img.shields.io/badge/Apache%20Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white" alt="Spark"/>
      <img src="https://img.shields.io/badge/Apache%20Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white" alt="Kafka"/>
      <img src="https://img.shields.io/badge/Apache%20Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white" alt="Airflow"/>
    </td>
  </tr>
  <tr>
    <td align="center"><b>Analytics & BI</b></td>
    <td>
      <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logoColor=black" alt="Power BI"/>
      <img src="https://img.shields.io/badge/DAX-F2C811?style=flat-square&labelColor=0D1117" alt="DAX"/>
      <img src="https://img.shields.io/badge/Tableau-E97627?style=flat-square" alt="Tableau"/>
      <img src="https://img.shields.io/badge/Looker%20Studio-4285F4?style=flat-square&logo=looker&logoColor=white" alt="Looker Studio"/>
      <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/>
      <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy"/>
    </td>
  </tr>
  <tr>
    <td align="center"><b>AI & ML</b></td>
    <td>
      <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
      <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/>
      <img src="https://img.shields.io/badge/RAG-A855F7?style=flat-square" alt="RAG"/>
      <img src="https://img.shields.io/badge/LLM%20Agents-00D9FF?style=flat-square&labelColor=0D1117" alt="LLM Agents"/>
      <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
    </td>
  </tr>
  <tr>
    <td align="center"><b>Backend & Web</b></td>
    <td><img src="https://skillicons.dev/icons?i=django,fastapi,spring,react,html,css&theme=dark" alt="Backend and web"/></td>
  </tr>
  <tr>
    <td align="center"><b>Databases & DevOps</b></td>
    <td><img src="https://skillicons.dev/icons?i=postgres,mysql,docker,azure,git,github,linux,vscode&theme=dark" alt="Databases and DevOps"/></td>
  </tr>
</table>

---

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>ERP Conversational Analytics</h3>
      <p>Ask your ERP questions in plain language and get answers, charts and alerts. Built for <b>ERPNext v16</b>, with role-based access, hidden SQL and a second security layer so AI never becomes a data leak.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
        <img src="https://img.shields.io/badge/LLM-A855F7?style=flat-square"/>
        <img src="https://img.shields.io/badge/ERPNext-0089FF?style=flat-square"/>
        <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
      </p>
      <sub>Repository going public soon</sub>
    </td>
    <td width="50%" valign="top">
      <h3>CubaComida & CubaPrecios</h3>
      <p>Price comparators for the Cuban market (food and electronics). Scraping, normalization and search so people can find the best price, and a bridge between buyers and local sellers.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
        <img src="https://img.shields.io/badge/Web%20Scraping-00D9FF?style=flat-square&labelColor=0D1117"/>
        <img src="https://img.shields.io/badge/Data%20Pipelines-1F6FEB?style=flat-square"/>
      </p>
      <sub>Live products used by real people</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/dkysuarez/paper-finder">Paper Finder</a></h3>
      <p>Browser extension that finds <b>legal, free versions</b> of academic papers, designed to go beyond Unpaywall.</p>
      <p>
        <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"/>
        <img src="https://img.shields.io/badge/WebExtensions-FF7139?style=flat-square&logo=firefoxbrowser&logoColor=white"/>
      </p>
      <a href="https://github.com/dkysuarez/paper-finder"><img src="https://img.shields.io/badge/View%20repo-%E2%86%92-0D1117?style=flat-square&labelColor=1F6FEB"/></a>
    </td>
    <td width="50%" valign="top">
      <h3>ON-CALL</h3>
      <p>A game-like web app to learn <b>Kafka, Airflow and Spark</b> by fixing simulated production incidents, because data engineering is learned under pressure.</p>
      <p>
        <img src="https://img.shields.io/badge/Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white"/>
        <img src="https://img.shields.io/badge/Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white"/>
        <img src="https://img.shields.io/badge/Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white"/>
      </p>
      <sub>In development</sub>
    </td>
  </tr>
</table>

---

## Journey

<details>
<summary><b>Click to expand</b></summary>
<br/>

| When | What | What it taught me |
|:---:|---|---|
| **2016** | Electronics repair | Behind every problem there's a person waiting |
| **2020** | Content creation & digital marketing | Data is only useful if people understand it |
| **Before SOAINT** | Web development, data analysis & data science (Wildnet Group) | Shipping beats perfect |
| **Now** | Data & AI Engineer at **SOAINT** | Enterprise data platforms, BI and AI for real clients |

</details>

---

## GitHub stats

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=dkysuarez&show_icons=true&rank_icon=github&hide_border=true&bg_color=0D1117&title_color=00D9FF&text_color=C9D1D9&icon_color=A855F7&ring_color=A855F7" alt="GitHub stats"/>
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=dkysuarez&layout=compact&langs_count=8&hide_border=true&bg_color=0D1117&title_color=00D9FF&text_color=C9D1D9" alt="Top languages"/>
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=dkysuarez&hide_border=true&background=0D1117&stroke=30363D&ring=A855F7&fire=00D9FF&currStreakNum=FFFFFF&sideNums=FFFFFF&currStreakLabel=00D9FF&sideLabels=C9D1D9&dates=8B949E" alt="GitHub streak"/>
</p>

<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=dkysuarez&bg_color=0D1117&color=C9D1D9&line=A855F7&point=00D9FF&area=true&area_color=A855F7&hide_border=true&custom_title=Contribution%20activity" alt="Activity graph"/>
</p>

<!-- 3D contribution calendar, generated daily by .github/workflows/profile-assets.yml -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./profile-3d-contrib/profile-night-rainbow.svg"/>
    <img src="./profile-3d-contrib/profile-gitblock.svg" alt="3D contribution calendar"/>
  </picture>
</p>

<!-- Snake, generated daily into the "output" branch by .github/workflows/profile-assets.yml -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dkysuarez/dkysuarez/output/github-snake-dark.svg"/>
    <img src="https://raw.githubusercontent.com/dkysuarez/dkysuarez/output/github-snake.svg" alt="Snake eating my contributions"/>
  </picture>
</p>

---

<p align="center">
  <i>"First I solve problems. Then I'm a programmer."</i>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:A855F7,55:1F6FEB,100:0D1117&height=120&section=footer" width="100%" alt="footer"/>
</p>
