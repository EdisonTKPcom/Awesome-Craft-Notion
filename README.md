<div align="center">

# Awesome Craft Notion [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.

<img src="assets/craft-notion.svg" alt="Pixel-art evening workshop with a window, stacked pages, a shelf of notes and a small table grid, labelled CRAFT NOTION" width="100%">

![Tools](https://img.shields.io/badge/tools-23-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-4-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-256.2k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Notion?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Notion/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Notion?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Notion/commits/main)

</div>

Notion is a proprietary cloud workspace, and most of the tools here need a Notion integration token to talk to the public Notion API. This list covers official SDKs and starters, official MCP and agent tooling, exporters, renderers and backup tools, and a short set of self-hosted wiki and workspace alternatives. Project-management alternatives are listed in Awesome Craft ClickUp and Awesome Craft Monday. AppFlowy, AFFiNE and Outline also appear in Awesome Craft SecondBrain. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-21.

## Contents

- [Dashboard](#dashboard)
- [Official SDKs and starters](#official-sdks-and-starters)
- [MCP servers and agent tools](#mcp-servers-and-agent-tools)
- [Exporters, renderers and backup](#exporters-renderers-and-backup)
- [Self-hosted workspace and wiki alternatives](#self-hosted-workspace-and-wiki-alternatives)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">23</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">256.2k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">26.4k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">12/23</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-21. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-21. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-21. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">256.2k</span>) and combined forks (<span class="ev-est">26.4k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (23 of 23 entries for stars, 23 of 23 for forks).
- Pushed in the last 30 days (<span class="ev-est">12/23</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-22. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>AppFlowy</b></td><td>Self-hosted workspace and wiki alternatives</td><td align="right"><span class="ev-fact">79.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>AFFiNE</b></td><td>Self-hosted workspace and wiki alternatives</td><td align="right"><span class="ev-fact">76.0k</span></td><td><code>███████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Outline</b></td><td>Self-hosted workspace and wiki alternatives</td><td align="right"><span class="ev-fact">41.3k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">4</td><td><b>Docmost</b></td><td>Self-hosted workspace and wiki alternatives</td><td align="right"><span class="ev-fact">22.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">5</td><td><b>Next.js Notion Starter Kit</b></td><td>Exporters, renderers and backup</td><td align="right"><span class="ev-fact">7.0k</span></td><td><code>██</code></td></tr>
<tr><td align="center">6</td><td><b>Notion SDK for JavaScript</b></td><td>Official SDKs and starters</td><td align="right"><span class="ev-fact">5.7k</span></td><td><code>█</code></td></tr>
<tr><td align="center">7</td><td><b>react-notion-x</b></td><td>Exporters, renderers and backup</td><td align="right"><span class="ev-fact">5.4k</span></td><td><code>█</code></td></tr>
<tr><td align="center">8</td><td><b>Notion MCP Server</b></td><td>MCP servers and agent tools</td><td align="right"><span class="ev-fact">4.7k</span></td><td><code>█</code></td></tr>
<tr><td align="center">9</td><td><b>notion-py</b></td><td>Exporters, renderers and backup</td><td align="right"><span class="ev-fact">4.4k</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>react-notion</b></td><td>Exporters, renderers and backup</td><td align="right"><span class="ev-fact">3.0k</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official SDKs and starters" : 8365
    "MCP servers and agent tools" : 6630
    "Exporters, renderers and backup" : 22222
    "Self-hosted workspace and wiki alternatives" : 218972
```

### Licences

![MIT](https://img.shields.io/badge/MIT-16-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-3-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-2-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-2-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with a Notion workspace. Mixed-licence repositories, non-OSI licences, unofficial or undocumented APIs and stale projects are flagged in the entry text.

## Official SDKs and starters

Official Notion API clients and starters, plus the widely used community Python SDK. They need a Notion integration token and talk to the public Notion API.


- [Notion Agents SDK for JavaScript](https://github.com/makenotion/notion-agents-sdk-js) - The Notion Agents SDK for JavaScript and TypeScript. ![Stars](https://img.shields.io/github/stars/makenotion/notion-agents-sdk-js?style=flat-square&label=%E2%AD%90)
- [Notion cookbook](https://github.com/makenotion/notion-cookbook) - A hub for getting started with Notion, including documentation, customizable scripts and quickstarts. ![Stars](https://img.shields.io/github/stars/makenotion/notion-cookbook?style=flat-square&label=%E2%AD%90)
- [Notion SDK for JavaScript](https://github.com/makenotion/notion-sdk-js) - The official Notion JavaScript client. ![Stars](https://img.shields.io/github/stars/makenotion/notion-sdk-js?style=flat-square&label=%E2%AD%90)
- [Notion SDK TypeScript starter](https://github.com/makenotion/notion-sdk-typescript-starter) - A template repository for getting started with the Notion SDK in TypeScript. GitHub reports no standard SPDX licence. ![Stars](https://img.shields.io/github/stars/makenotion/notion-sdk-typescript-starter?style=flat-square&label=%E2%AD%90)
- [notion-sdk-py](https://github.com/ramnes/notion-sdk-py) - A Notion API client SDK rewritten in Python, with sync and async support. This is a community SDK, not an official makenotion repository. ![Stars](https://img.shields.io/github/stars/ramnes/notion-sdk-py?style=flat-square&label=%E2%AD%90)

## MCP servers and agent tools

Official and community MCP servers, skills and coding-tool plugins that let an assistant work with a Notion workspace.


- [Claude Code Notion plugin](https://github.com/makenotion/claude-code-notion-plugin) - An official plugin that connects Claude Code to Notion. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/makenotion/claude-code-notion-plugin?style=flat-square&label=%E2%AD%90)
- [Cursor Notion plugin](https://github.com/makenotion/cursor-notion-plugin) - Notion skills and the Notion MCP server packaged as a Cursor plugin. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/makenotion/cursor-notion-plugin?style=flat-square&label=%E2%AD%90)
- [Lore](https://github.com/makenotion/lore) - Persistent, shared AI memory backed by Notion, for MCP-compatible assistants. This repository is archived. ![Stars](https://img.shields.io/github/stars/makenotion/lore?style=flat-square&label=%E2%AD%90)
- [mcp-notion-server](https://github.com/suekou/mcp-notion-server) - A community Model Context Protocol server for connecting Notion to MCP-compatible clients. An official Notion MCP server is also listed in this section. ![Stars](https://img.shields.io/github/stars/suekou/mcp-notion-server?style=flat-square&label=%E2%AD%90)
- [Notion MCP Server](https://github.com/makenotion/notion-mcp-server) - The official Notion MCP server. ![Stars](https://img.shields.io/github/stars/makenotion/notion-mcp-server?style=flat-square&label=%E2%AD%90)
- [Notion skills](https://github.com/makenotion/skills) - Official Notion skills for agents. ![Stars](https://img.shields.io/github/stars/makenotion/skills?style=flat-square&label=%E2%AD%90)
- [Notion skills GitHub sync](https://github.com/makenotion/notion-skills-github-sync) - A tool to sync agent skills from Notion into a GitHub plugin marketplace. ![Stars](https://img.shields.io/github/stars/makenotion/notion-skills-github-sync?style=flat-square&label=%E2%AD%90)

## Exporters, renderers and backup

Tools that export Notion pages to Markdown or other formats, render Notion content on a website, or back up a workspace. Clients that use unofficial or undocumented APIs are flagged.


- [Next.js Notion Starter Kit](https://github.com/transitive-bullshit/nextjs-notion-starter-kit) - A starter kit for building websites with Next.js and Notion. ![Stars](https://img.shields.io/github/stars/transitive-bullshit/nextjs-notion-starter-kit?style=flat-square&label=%E2%AD%90)
- [notion-backup](https://github.com/darobin/notion-backup) - A simple command to back up a Notion workspace. This snapshot last saw a push on 2024-10-03. Stale: last push 2024-10-03, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/darobin/notion-backup?style=flat-square&label=%E2%AD%90)
- [notion-exporter](https://github.com/yannbolliger/notion-exporter) - A CLI tool and TypeScript library for exporting Markdown and CSV files from any Notion page, using Notion's web-app export feature. ![Stars](https://img.shields.io/github/stars/yannbolliger/notion-exporter?style=flat-square&label=%E2%AD%90)
- [notion-py](https://github.com/jamalex/notion-py) - An unofficial Python API client for Notion.so. This client targets Notion's older unofficial API and is not the current official public API SDK. ![Stars](https://img.shields.io/github/stars/jamalex/notion-py?style=flat-square&label=%E2%AD%90)
- [notion-to-md](https://github.com/souvikinator/notion-to-md) - A Notion conversion engine that turns Notion pages, blocks or lists into Markdown, MDX, JSX, HTML, LaTeX and other formats. ![Stars](https://img.shields.io/github/stars/souvikinator/notion-to-md?style=flat-square&label=%E2%AD%90)
- [react-notion](https://github.com/splitbee/react-notion) - A React renderer for Notion pages, intended for using Notion as a CMS for a blog, documentation or personal site. react-notion-x, also listed in this section, is a later TypeScript renderer in the same family. This snapshot last saw a push on 2024-10-28. Stale: last push 2024-10-28, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/splitbee/react-notion?style=flat-square&label=%E2%AD%90)
- [react-notion-x](https://github.com/NotionX/react-notion-x) - A fast React renderer for Notion, with TypeScript support. ![Stars](https://img.shields.io/github/stars/NotionX/react-notion-x?style=flat-square&label=%E2%AD%90)

## Self-hosted workspace and wiki alternatives

Open-source, self-hostable wiki and workspace tools. Notion itself is not self-hosted. AppFlowy, AFFiNE and Outline are also listed in Awesome Craft SecondBrain. Project-management alternatives such as Plane, Huly, OpenProject, Taiga, Vikunja and Leantime are listed in Awesome Craft ClickUp. Board tools such as Focalboard, WeKan and Kanboard are listed in Awesome Craft Monday.


- [AFFiNE](https://github.com/toeverything/AFFiNE) - A knowledge base that combines documents, whiteboards and databases. GitHub reports no standard SPDX licence: most of the client is MIT, while packages under packages/backend and packages/common/native use the AFFiNE Enterprise Edition licence. Also listed in Awesome Craft SecondBrain. ![Stars](https://img.shields.io/github/stars/toeverything/AFFiNE?style=flat-square&label=%E2%AD%90)
- [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) - An open-source AI workspace and Notion alternative where you keep control of your data, with desktop, iOS and Android clients. Also listed in Awesome Craft SecondBrain. ![Stars](https://img.shields.io/github/stars/AppFlowy-IO/AppFlowy?style=flat-square&label=%E2%AD%90)
- [Docmost](https://github.com/docmost/docmost) - Open-source collaborative wiki and documentation software. ![Stars](https://img.shields.io/github/stars/docmost/docmost?style=flat-square&label=%E2%AD%90)
- [Outline](https://github.com/outline/outline) - A team knowledge base and wiki that is markdown-compatible and self-hostable. The repository is under Business Source License 1.1, which is not an OSI licence. Also listed in Awesome Craft SecondBrain. ![Stars](https://img.shields.io/github/stars/outline/outline?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Notion&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Notion&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
