/* karya-skills GitHub Pages Explorer
 * Zero external deps. Safe DOM rendering only (no innerHTML).
 */
(() => {
  "use strict";

  const REPO_URL = "https://github.com/hemilkaklotar/karya-skills";
  const STAGE_GROUPS = {
    "00-orchestrate": "foundation",
    "01-index": "foundation",
    "02-discover": "foundation",
    "03-bootstrap": "foundation",
    "04-architect": "build",
    "05-implement": "build",
    "06-ui-craft": "build",
    "07-verify": "quality",
    "08-security": "quality",
    "09-performance": "ops",
    "10-refactor": "ops",
    "11-deploy": "ops",
  };

  const AGENT_INSTALL = {
    all: {
      code:
        "# Install all 12 skills globally (zero prompts)\n" +
        "npx skills add hemilkaklotar/karya-skills --all -g -y\n\n" +
        "# Or preview all 12 skills without installing\n" +
        "npx skills add hemilkaklotar/karya-skills --list",
      note: "Works with skills.sh auto-detection across Antigravity, Claude Code, Codex, Cursor, Gemini CLI, and OpenCode.",
    },
    claude: {
      code: "npx skills add hemilkaklotar/karya-skills --all -g -a claude-code -y",
      note: "Installs all 12 skills globally for Claude Code (~/.claude/skills/). Drop -g for project-local install.",
    },
    codex: {
      code: "npx skills add hemilkaklotar/karya-skills --all -g -a codex -y",
      note: "Installs all 12 skills globally for OpenAI Codex CLI.",
    },
    cursor: {
      code: "npx skills add hemilkaklotar/karya-skills --all -a cursor -y",
      note: "Installs all 12 skills into the current Cursor project.",
    },
    gemini: {
      code: "npx skills add hemilkaklotar/karya-skills --all -g -a gemini-cli -y",
      note: "Installs all 12 skills globally for Gemini CLI.",
    },
    opencode: {
      code: "npx skills add hemilkaklotar/karya-skills --all -g -a opencode -y",
      note: "Installs all 12 skills globally for OpenCode.",
    },
    routing: {
      code:
        "# Copy AGENTS.snippet.md and Cursor alwaysApply .mdc rule into a project\n" +
        "python3 scripts/sync_skills.py --install-routing .\n\n" +
        "# Install Claude Code UserPromptSubmit auto-router hook\n" +
        "python3 scripts/sync_skills.py --install-claude-hook ~/.claude",
      note: "Adds an always-loaded router so agents automatically invoke matching skills without typing /skill-name.",
    },
    python: {
      code:
        "git clone https://github.com/hemilkaklotar/karya-skills.git\n" +
        "cd karya-skills\n" +
        "python3 scripts/sync_skills.py --link-to ~/.agents/skills --install-routing .\n" +
        "python3 scripts/build_repomap.py\n" +
        "python3 scripts/validate_skills.py\n" +
        "python3 scripts/run_trigger_evals.py --mode rules",
      note: "Zero-Node alternative using Python 3 standard library only (use `python` on Windows if `python3` is unmapped).",
    },
  };

  const state = {
    manifest: null,
    basePrefix: "./",
    activeGroup: "all",
    query: "",
    selectedNode: "samnvaya",
    activeSkill: null,
    lastTriggerEl: null,
    docCache: new Map(),
    toastTimer: null,
  };

  const els = {
    themeToggle: document.getElementById("theme-toggle"),
    metricSkills: document.getElementById("metric-skills"),
    metricRefs: document.getElementById("metric-refs"),
    metricEdges: document.getElementById("metric-edges"),
    metricMissing: document.getElementById("metric-missing"),
    search: document.getElementById("skill-search"),
    filters: Array.from(document.querySelectorAll(".filter-pill")),
    resultsCount: document.getElementById("results-count"),
    grid: document.getElementById("skills-grid"),
    empty: document.getElementById("skills-empty"),
    error: document.getElementById("skills-error"),
    errorMsg: document.getElementById("skills-error-msg"),
    resetBtn: document.getElementById("reset-filters-btn"),
    retryBtn: document.getElementById("retry-load-btn"),
    graphStage: document.getElementById("graph-stage"),
    graphEdges: document.getElementById("graph-edges"),
    graphHub: document.getElementById("graph-hub"),
    graphNodes: document.getElementById("graph-nodes"),
    graphReadout: document.getElementById("graph-readout"),
    agentTabs: Array.from(document.querySelectorAll("#agent-tabs .tab-btn")),
    installPanel: document.getElementById("panel-install"),
    installCode: document.getElementById("install-code"),
    installNote: document.getElementById("install-note"),
    copyInstallBtn: document.getElementById("copy-install-btn"),
    heroInstallCmd: document.getElementById("hero-install-cmd"),
    copyHeroBtn: document.getElementById("copy-hero-btn"),
    drawer: document.getElementById("skill-drawer"),
    drawerStage: document.getElementById("drawer-stage"),
    drawerRole: document.getElementById("drawer-role"),
    drawerVersion: document.getElementById("drawer-version"),
    drawerTitle: document.getElementById("drawer-title"),
    drawerClose: document.getElementById("drawer-close-btn"),
    drawerTabs: document.getElementById("drawer-tabs"),
    drawerBody: document.getElementById("drawer-body"),
    toast: document.getElementById("toast"),
  };

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function showToast(message) {
    if (state.toastTimer) clearTimeout(state.toastTimer);
    els.toast.textContent = message;
    els.toast.hidden = false;
    state.toastTimer = setTimeout(() => {
      els.toast.hidden = true;
    }, 2200);
  }

  function copyText(text, label) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard
        .writeText(text)
        .then(() => showToast(label || "Copied to clipboard"))
        .catch(() => fallbackCopy(text, label));
    } else {
      fallbackCopy(text, label);
    }
  }

  function fallbackCopy(text, label) {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    try {
      document.execCommand("copy");
      showToast(label || "Copied to clipboard");
    } catch (_) {
      showToast("Copy unavailable — select text manually");
    }
    area.remove();
  }

  function initTheme() {
    const apply = (theme) => {
      document.documentElement.dataset.theme = theme;
      els.themeToggle.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      try {
        localStorage.setItem("karya-theme", theme);
      } catch (_) {
        /* ignore storage restrictions */
      }
      if (state.manifest) drawGraphEdges();
    };
    const initial = document.documentElement.dataset.theme === "dark" ? "dark" : "light";
    els.themeToggle.setAttribute("aria-pressed", initial === "dark" ? "true" : "false");
    els.themeToggle.addEventListener("click", () => {
      apply(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
    });
  }

  async function fetchManifest() {
    const candidates = ["./", "../"];
    let lastError = null;
    for (const prefix of candidates) {
      try {
        const res = await fetch(prefix + "skills-manifest.json", { cache: "no-cache" });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        if (!data || !Array.isArray(data.skills)) throw new Error("Invalid manifest schema");
        state.basePrefix = prefix;
        return data;
      } catch (err) {
        lastError = err;
      }
    }
    throw lastError || new Error("Unable to load skills-manifest.json");
  }

  function updateMetrics(manifest) {
    const totalRefs = manifest.skills.reduce(
      (sum, s) => sum + (Array.isArray(s.references) ? s.references.length : 0),
      0
    );
    const totalEdges = Object.values(manifest.graph?.connects_to || {}).reduce(
      (sum, arr) => sum + (Array.isArray(arr) ? arr.length : 0),
      0
    );
    const missingCount = Array.isArray(manifest.graph?.missing_links)
      ? manifest.graph.missing_links.length
      : 0;

    els.metricSkills.textContent = String(manifest.skill_count);
    els.metricRefs.textContent = String(totalRefs);
    els.metricEdges.textContent = String(totalEdges);
    els.metricMissing.textContent = String(missingCount);
  }

  function matchesFilter(skill) {
    if (state.activeGroup !== "all") {
      const grp = STAGE_GROUPS[skill.stage] || "ops";
      if (grp !== state.activeGroup) return false;
    }
    const q = state.query.trim().toLowerCase();
    if (!q) return true;
    const haystack = [
      skill.name,
      skill.stage,
      skill.swarm_role,
      skill.description,
      ...(skill.triggers || []),
      ...(skill.consumes || []),
      ...(skill.produces || []),
      ...(skill.connects_to || []),
    ]
      .join(" ")
      .toLowerCase();
    return haystack.includes(q);
  }

  function renderGrid() {
    if (!state.manifest) return;
    const filtered = state.manifest.skills.filter(matchesFilter);
    els.grid.setAttribute("aria-busy", "false");
    els.grid.replaceChildren();

    els.resultsCount.textContent = `Showing ${filtered.length} of ${state.manifest.skill_count} skills`;
    els.empty.hidden = filtered.length > 0;
    els.grid.hidden = filtered.length === 0;

    for (const skill of filtered) {
      const card = el("button", "skill-card");
      card.type = "button";
      card.setAttribute("aria-label", `Inspect ${skill.name} skill`);

      const top = el("div", "card-top");
      top.append(el("span", "stage-badge", skill.stage));
      top.append(
        el(
          "span",
          "edge-count",
          `${(skill.connects_to || []).length} links · ${(skill.references || []).length} refs`
        )
      );

      const title = el("h3", "", skill.name);
      const role = el("p", "skill-role", skill.swarm_role || "specialist");
      const desc = el("p", "skill-desc", skill.description);

      const footer = el("div", "card-footer");
      footer.append(el("span", "", `v${skill.version || "1.0.0"}`));
      footer.append(el("strong", "", "Open docs →"));

      card.append(top, title, role, desc, footer);
      card.addEventListener("click", () => openDrawer(skill, card));
      els.grid.append(card);
    }
  }

  function renderGraph() {
    if (!state.manifest) return;
    els.graphHub.replaceChildren();
    els.graphNodes.replaceChildren();

    const skills = state.manifest.skills;
    const hubSkill = skills.find((s) => s.name === "samnvaya") || skills[0];
    const others = skills.filter((s) => s.name !== hubSkill.name);

    const makeNode = (skill, isHub) => {
      const btn = el("button", isHub ? "graph-node graph-node-hub" : "graph-node");
      btn.type = "button";
      btn.dataset.skill = skill.name;
      btn.append(el("span", "node-stage", skill.stage));
      btn.append(el("span", "node-name", skill.name));

      btn.addEventListener("mouseenter", () => {
        state.selectedNode = skill.name;
        updateGraphHighlight();
      });
      btn.addEventListener("focus", () => {
        state.selectedNode = skill.name;
        updateGraphHighlight();
      });
      btn.addEventListener("click", () => {
        state.selectedNode = skill.name;
        updateGraphHighlight();
        openDrawer(skill, btn);
      });
      return btn;
    };

    els.graphHub.append(makeNode(hubSkill, true));
    for (const s of others) {
      els.graphNodes.append(makeNode(s, false));
    }

    requestAnimationFrame(() => updateGraphHighlight());
  }

  function updateGraphHighlight() {
    if (!state.manifest) return;
    const active = state.selectedNode;
    const outSet = new Set(state.manifest.graph?.connects_to?.[active] || []);
    const inSet = new Set(state.manifest.graph?.connected_from?.[active] || []);

    const nodes = els.graphStage.querySelectorAll(".graph-node");
    for (const node of nodes) {
      const name = node.dataset.skill;
      node.classList.toggle("is-selected", name === active);
      node.classList.toggle("is-outbound", name !== active && outSet.has(name));
      node.classList.toggle("is-inbound", name !== active && !outSet.has(name) && inSet.has(name));
      node.classList.toggle(
        "is-dimmed",
        name !== active && !outSet.has(name) && !inSet.has(name)
      );
    }

    els.graphReadout.textContent = `${active} connects to ${outSet.size} skill(s) and is called by ${inSet.size} skill(s). Click to inspect docs.`;
    drawGraphEdges();
  }

  function drawGraphEdges() {
    if (!state.manifest) return;
    const svg = els.graphEdges;
    const stageRect = els.graphStage.getBoundingClientRect();
    if (stageRect.width === 0 || stageRect.height === 0) return;

    svg.setAttribute("viewBox", `0 0 ${stageRect.width} ${stageRect.height}`);
    svg.replaceChildren();

    const active = state.selectedNode;
    const outList = state.manifest.graph?.connects_to?.[active] || [];
    const inList = state.manifest.graph?.connected_from?.[active] || [];
    const nodeMap = new Map();
    for (const btn of els.graphStage.querySelectorAll(".graph-node")) {
      const r = btn.getBoundingClientRect();
      nodeMap.set(btn.dataset.skill, {
        cx: r.left - stageRect.left + r.width / 2,
        cy: r.top - stageRect.top + r.height / 2,
      });
    }

    const src = nodeMap.get(active);
    if (!src) return;

    const styles = getComputedStyle(document.documentElement);
    const outColor = styles.getPropertyValue("--accent-primary").trim();
    const inColor = styles.getPropertyValue("--edge-in").trim();
    const NS = "http://www.w3.org/2000/svg";

    const addEdge = (targetName, dashed) => {
      const dst = nodeMap.get(targetName);
      if (!dst || targetName === active) return;
      const line = document.createElementNS(NS, "path");
      const midY = (src.cy + dst.cy) / 2;
      const d = `M ${src.cx} ${src.cy} Q ${src.cx} ${midY} ${dst.cx} ${dst.cy}`;
      line.setAttribute("d", d);
      line.setAttribute("fill", "none");
      line.setAttribute("stroke", dashed ? inColor : outColor);
      line.setAttribute("stroke-width", dashed ? "1.4" : "1.9");
      line.setAttribute("stroke-opacity", dashed ? "0.5" : "0.75");
      if (dashed) line.setAttribute("stroke-dasharray", "4 4");
      svg.append(line);
    };

    const outSet = new Set(outList);
    for (const name of inList) {
      if (!outSet.has(name)) addEdge(name, true);
    }
    for (const name of outList) addEdge(name, false);
  }

  /* ------------------------------------------------------------------------
   * Install Tabs (Keyboard Arrow/Home/End Support)
   * ------------------------------------------------------------------------ */
  function selectAgentTab(agentId, focusTab) {
    const info = AGENT_INSTALL[agentId] || AGENT_INSTALL.all;
    els.installCode.textContent = info.code;
    els.installNote.textContent = info.note;
    for (const tab of els.agentTabs) {
      const active = tab.dataset.agent === agentId;
      tab.setAttribute("aria-selected", active ? "true" : "false");
      tab.setAttribute("tabindex", active ? "0" : "-1");
      if (active) {
        els.installPanel.setAttribute("aria-labelledby", tab.id);
        if (focusTab) tab.focus();
      }
    }
  }

  function initInstallTabs() {
    selectAgentTab("all", false);
    if (els.copyHeroBtn && els.heroInstallCmd) {
      els.copyHeroBtn.addEventListener("click", () => {
        copyText(els.heroInstallCmd.textContent || "", "skills.sh command copied");
      });
    }
    for (let i = 0; i < els.agentTabs.length; i += 1) {
      const tab = els.agentTabs[i];
      tab.addEventListener("click", () => selectAgentTab(tab.dataset.agent, false));
      tab.addEventListener("keydown", (e) => {
        let next = -1;
        if (e.key === "ArrowRight") next = (i + 1) % els.agentTabs.length;
        else if (e.key === "ArrowLeft") next = (i - 1 + els.agentTabs.length) % els.agentTabs.length;
        else if (e.key === "Home") next = 0;
        else if (e.key === "End") next = els.agentTabs.length - 1;
        if (next >= 0) {
          e.preventDefault();
          selectAgentTab(els.agentTabs[next].dataset.agent, true);
        }
      });
    }
    els.copyInstallBtn.addEventListener("click", () => {
      copyText(els.installCode.textContent || "", "Install command copied");
    });
  }

  /* ------------------------------------------------------------------------
   * Safe Markdown-to-DOM Renderer (Zero innerHTML)
   * ------------------------------------------------------------------------ */
  function isSafeHref(href) {
    if (!href) return false;
    const trimmed = href.trim();
    if (trimmed.startsWith("#") || trimmed.startsWith("./") || trimmed.startsWith("../")) return true;
    try {
      const parsed = new URL(trimmed, window.location.origin);
      return parsed.protocol === "https:" || parsed.protocol === "http:";
    } catch (_) {
      return false;
    }
  }

  function appendInline(parent, text, skill) {
    const tokenRe = /(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))/g;
    let lastIndex = 0;
    let match;
    while ((match = tokenRe.exec(text)) !== null) {
      if (match.index > lastIndex) {
        parent.append(document.createTextNode(text.slice(lastIndex, match.index)));
      }
      const token = match[0];
      if (token.startsWith("`") && token.endsWith("`")) {
        parent.append(el("code", "", token.slice(1, -1)));
      } else if (token.startsWith("**") && token.endsWith("**")) {
        parent.append(el("strong", "", token.slice(2, -2)));
      } else {
        const m = token.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
        if (m) {
          const label = m[1];
          const href = m[2].trim();
          if (href.startsWith("references/") && skill) {
            const btn = el("button", "chip-link", label);
            btn.type = "button";
            btn.addEventListener("click", () => loadDrawerMarkdown(skill, href));
            parent.append(btn);
          } else if (isSafeHref(href)) {
            const a = el("a", "", label);
            a.href = href;
            if (/^https?:/i.test(href)) {
              a.target = "_blank";
              a.rel = "noopener noreferrer";
            }
            parent.append(a);
          } else {
            parent.append(document.createTextNode(label));
          }
        }
      }
      lastIndex = tokenRe.lastIndex;
    }
    if (lastIndex < text.length) {
      parent.append(document.createTextNode(text.slice(lastIndex)));
    }
  }

  function stripFrontmatter(md) {
    const lines = md.split(/\r?\n/);
    if (lines[0]?.trim() !== "---") return md;
    for (let i = 1; i < lines.length; i += 1) {
      if (lines[i].trim() === "---") return lines.slice(i + 1).join("\n");
    }
    return md;
  }

  function renderMarkdown(md, skill) {
    const container = el("div", "md-view");
    const lines = stripFrontmatter(md).split(/\r?\n/);
    let i = 0;

    while (i < lines.length) {
      const line = lines[i];
      if (!line.trim()) {
        i += 1;
        continue;
      }

      if (line.trim().startsWith("```")) {
        const codeLines = [];
        i += 1;
        while (i < lines.length && !lines[i].trim().startsWith("```")) {
          codeLines.push(lines[i]);
          i += 1;
        }
        i += 1;
        const pre = el("pre");
        pre.append(el("code", "", codeLines.join("\n")));
        container.append(pre);
        continue;
      }

      const heading = line.match(/^(#{1,3})\s+(.+)$/);
      if (heading) {
        const tag = "h" + heading[1].length;
        const h = el(tag);
        appendInline(h, heading[2], skill);
        container.append(h);
        i += 1;
        continue;
      }

      if (line.includes("|") && i + 1 < lines.length && /^\|?[\s:|-]+\|[\s:|-]*$/.test(lines[i + 1])) {
        const table = el("table");
        const thead = el("thead");
        const headerRow = el("tr");
        const parseRow = (r) => r.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map((c) => c.trim());
        for (const cell of parseRow(line)) {
          const th = el("th");
          appendInline(th, cell, skill);
          headerRow.append(th);
        }
        thead.append(headerRow);
        table.append(thead);
        const tbody = el("tbody");
        i += 2;
        while (i < lines.length && lines[i].includes("|") && lines[i].trim()) {
          const tr = el("tr");
          for (const cell of parseRow(lines[i])) {
            const td = el("td");
            appendInline(td, cell, skill);
            tr.append(td);
          }
          tbody.append(tr);
          i += 1;
        }
        table.append(tbody);
        container.append(table);
        continue;
      }

      if (/^\s*[-*]\s+/.test(line)) {
        const ul = el("ul");
        while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) {
          const li = el("li");
          appendInline(li, lines[i].replace(/^\s*[-*]\s+/, ""), skill);
          ul.append(li);
          i += 1;
        }
        container.append(ul);
        continue;
      }

      if (/^\s*\d+\.\s+/.test(line)) {
        const ol = el("ol");
        while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) {
          const li = el("li");
          appendInline(li, lines[i].replace(/^\s*\d+\.\s+/, ""), skill);
          ol.append(li);
          i += 1;
        }
        container.append(ol);
        continue;
      }

      const paraLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !lines[i].trim().startsWith("```") &&
        !/^#{1,3}\s+/.test(lines[i]) &&
        !/^\s*[-*]\s+/.test(lines[i]) &&
        !/^\s*\d+\.\s+/.test(lines[i])
      ) {
        paraLines.push(lines[i].trim());
        i += 1;
      }
      const p = el("p");
      appendInline(p, paraLines.join(" "), skill);
      container.append(p);
    }

    return container;
  }

  /* ------------------------------------------------------------------------
   * Skill Inspector Drawer
   * ------------------------------------------------------------------------ */
  function openDrawer(skill, triggerEl) {
    state.activeSkill = skill;
    if (triggerEl) state.lastTriggerEl = triggerEl;

    els.drawerStage.textContent = skill.stage;
    els.drawerRole.textContent = skill.swarm_role;
    els.drawerVersion.textContent = `v${skill.version || "1.0.0"}`;
    els.drawerTitle.textContent = skill.name;

    buildDrawerTabs(skill, "overview");
    renderOverview(skill);

    if (!els.drawer.open) {
      els.drawer.showModal();
    }
    els.drawerClose.focus();
  }

  function buildDrawerTabs(skill, activeDocKey) {
    els.drawerTabs.replaceChildren();
    const items = [
      { key: "overview", label: "Overview" },
      { key: "SKILL.md", label: "SKILL.md" },
      ...(skill.references || []).map((r) => ({ key: r, label: r.replace(/^references\//, "") })),
    ];

    for (const item of items) {
      const btn = el("button", "drawer-tab", item.label);
      btn.type = "button";
      btn.setAttribute("role", "tab");
      btn.setAttribute("aria-selected", item.key === activeDocKey ? "true" : "false");
      btn.addEventListener("click", () => {
        if (item.key === "overview") {
          buildDrawerTabs(skill, "overview");
          renderOverview(skill);
        } else {
          loadDrawerMarkdown(skill, item.key);
        }
      });
      els.drawerTabs.append(btn);
    }
  }

  function renderOverview(skill) {
    els.drawerBody.replaceChildren();

    const descBlock = el("div", "overview-block");
    descBlock.append(el("h3", "", "Mission"));
    descBlock.append(el("p", "overview-lead", skill.description));
    els.drawerBody.append(descBlock);

    if ((skill.triggers || []).length) {
      const trigBlock = el("div", "overview-block");
      trigBlock.append(el("h3", "", "Activation Triggers"));
      const ul = el("ul", "drawer-list");
      for (const t of skill.triggers) ul.append(el("li", "", t));
      trigBlock.append(ul);
      els.drawerBody.append(trigBlock);
    }

    const addChips = (title, values) => {
      if (!values || !values.length) return;
      const blk = el("div", "overview-block");
      blk.append(el("h3", "", title));
      const ul = el("ul", "chip-list");
      for (const v of values) ul.append(el("li", "chip", v));
      blk.append(ul);
      els.drawerBody.append(blk);
    };

    addChips("Consumes", skill.consumes);
    addChips("Produces", skill.produces);

    const addLinks = (title, names) => {
      if (!names || !names.length) return;
      const blk = el("div", "overview-block");
      blk.append(el("h3", "", title));
      const ul = el("ul", "chip-list");
      for (const name of names) {
        const li = el("li");
        const btn = el("button", "chip-link", name);
        btn.type = "button";
        btn.addEventListener("click", () => {
          const target = state.manifest.skills.find((s) => s.name === name);
          if (target) openDrawer(target, null);
        });
        li.append(btn);
        ul.append(li);
      }
      blk.append(ul);
      els.drawerBody.append(blk);
    };

    addLinks("Connects To", skill.connects_to);
    addLinks("Called By", state.manifest.graph?.connected_from?.[skill.name] || []);

    const pathBlock = el("div", "overview-block");
    pathBlock.append(el("h3", "", "Install via skills.sh"));
    const addCmd = `npx skills add hemilkaklotar/karya-skills --skill ${skill.name} -g -y`;
    const useCmd = `npx skills use hemilkaklotar/karya-skills@${skill.name}`;
    for (const [cmd, toastLabel] of [
      [addCmd, `Install command copied for ${skill.name}`],
      [useCmd, `Instant-use command copied for ${skill.name}`],
    ]) {
      const row = el("div", "code-box");
      const pre = el("pre");
      pre.append(el("code", "", cmd));
      const copyBtn = el("button", "btn btn-secondary btn-sm", "Copy");
      copyBtn.type = "button";
      copyBtn.addEventListener("click", () => copyText(cmd, toastLabel));
      row.append(pre, copyBtn);
      pathBlock.append(row);
    }
    els.drawerBody.append(pathBlock);
  }

  async function loadDrawerMarkdown(skill, relPath) {
    buildDrawerTabs(skill, relPath);
    els.drawerBody.replaceChildren();
    els.drawerBody.append(el("p", "results-count", `Loading ${relPath}…`));

    const fullRel = `${skill.path}/${relPath}`;
    const ghUrl = `${REPO_URL}/blob/main/${fullRel}`;

    const showContent = (raw) => {
      els.drawerBody.replaceChildren();
      const sourceRow = el("div", "md-source-row");
      sourceRow.append(el("span", "", fullRel));
      const ghLink = el("a", "", "View on GitHub →");
      ghLink.href = ghUrl;
      ghLink.target = "_blank";
      ghLink.rel = "noopener noreferrer";
      sourceRow.append(ghLink);
      els.drawerBody.append(sourceRow, renderMarkdown(raw, skill));
      els.drawerBody.scrollTop = 0;
    };

    if (state.docCache.has(fullRel)) {
      showContent(state.docCache.get(fullRel));
      return;
    }

    try {
      const res = await fetch(state.basePrefix + fullRel, { cache: "no-cache" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const text = await res.text();
      state.docCache.set(fullRel, text);
      showContent(text);
    } catch (err) {
      els.drawerBody.replaceChildren();
      const panel = el("div", "state-panel state-error");
      panel.append(el("h3", "", "Could not load document"));
      panel.append(el("p", "", `${fullRel} failed to load (${err.message}).`));
      const link = el("a", "btn btn-secondary", "Open on GitHub");
      link.href = ghUrl;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      panel.append(link);
      els.drawerBody.append(panel);
    }
  }

  function closeDrawer() {
    if (els.drawer.open) els.drawer.close();
  }

  function initDrawer() {
    els.drawerClose.addEventListener("click", closeDrawer);
    els.drawer.addEventListener("click", (e) => {
      if (e.target === els.drawer) closeDrawer();
    });
    els.drawer.addEventListener("close", () => {
      if (state.lastTriggerEl && typeof state.lastTriggerEl.focus === "function") {
        state.lastTriggerEl.focus();
      }
    });
  }

  /* ------------------------------------------------------------------------
   * Search, Filter & Keyboard Shortcuts
   * ------------------------------------------------------------------------ */
  function initFilters() {
    els.search.addEventListener("input", () => {
      state.query = els.search.value;
      renderGrid();
    });

    for (const pill of els.filters) {
      pill.addEventListener("click", () => {
        state.activeGroup = pill.dataset.group;
        for (const p of els.filters) {
          const active = p === pill;
          p.classList.toggle("is-active", active);
          p.setAttribute("aria-pressed", active ? "true" : "false");
        }
        renderGrid();
      });
    }

    els.resetBtn.addEventListener("click", () => {
      state.query = "";
      state.activeGroup = "all";
      els.search.value = "";
      for (const p of els.filters) {
        const active = p.dataset.group === "all";
        p.classList.toggle("is-active", active);
        p.setAttribute("aria-pressed", active ? "true" : "false");
      }
      renderGrid();
      els.search.focus();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && !els.drawer.open) {
        const tag = document.activeElement?.tagName;
        if (tag !== "INPUT" && tag !== "TEXTAREA") {
          e.preventDefault();
          els.search.focus();
        }
      } else if (e.key === "Escape" && !els.drawer.open && document.activeElement === els.search && els.search.value) {
        state.query = "";
        els.search.value = "";
        renderGrid();
      }
    });
  }

  async function boot() {
    els.error.hidden = true;
    els.grid.hidden = false;
    els.grid.setAttribute("aria-busy", "true");
    try {
      const manifest = await fetchManifest();
      state.manifest = manifest;
      updateMetrics(manifest);
      renderGrid();
      renderGraph();
    } catch (err) {
      els.grid.hidden = true;
      els.grid.setAttribute("aria-busy", "false");
      els.resultsCount.textContent = "Failed to load manifest";
      els.errorMsg.textContent = `Could not fetch skills-manifest.json (${err.message}). Serve the repo with an HTTP server to preview locally.`;
      els.error.hidden = false;
    }
  }

  initTheme();
  initInstallTabs();
  initDrawer();
  initFilters();
  els.retryBtn.addEventListener("click", boot);

  if (typeof ResizeObserver === "function") {
    const ro = new ResizeObserver(() => drawGraphEdges());
    ro.observe(els.graphStage);
  } else {
    window.addEventListener("resize", () => drawGraphEdges());
  }

  boot();
})();
