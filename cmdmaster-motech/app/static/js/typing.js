(function () {
  "use strict";

  const cfg = window.CMD_MASTER || {};
  const modeChips = document.getElementById("modeChips");
  const timeChips = document.getElementById("timeChips");
  const startBtn = document.getElementById("startBtn");
  const arena = document.getElementById("arena");
  const resultsPanel = document.getElementById("resultsPanel");
  const commandLine = document.getElementById("commandLine");
  const commandDesc = document.getElementById("commandDesc");
  const commandProgress = document.getElementById("commandProgress");
  const hiddenInput = document.getElementById("hiddenInput");
  const quitBtn = document.getElementById("quitBtn");
  const restartBtn = document.getElementById("restartBtn");
  const tryAgainBtn = document.getElementById("tryAgainBtn");
  const keyboardEl = document.getElementById("keyboard");

  if (!arena) return; // Not on the training page.

  const statTime = document.getElementById("statTime");
  const statWpm = document.getElementById("statWpm");
  const statAccuracy = document.getElementById("statAccuracy");
  const statCombo = document.getElementById("statCombo");
  const statMistakes = document.getElementById("statMistakes");

  let selectedMode = "mixed";
  let selectedTime = 60;

  modeChips.addEventListener("click", (e) => {
    const btn = e.target.closest(".config-chip");
    if (!btn) return;
    [...modeChips.children].forEach((c) => c.classList.remove("active"));
    btn.classList.add("active");
    selectedMode = btn.dataset.mode;
  });

  timeChips.addEventListener("click", (e) => {
    const btn = e.target.closest(".config-chip");
    if (!btn) return;
    [...timeChips.children].forEach((c) => c.classList.remove("active"));
    btn.classList.add("active");
    selectedTime = parseInt(btn.dataset.time, 10);
  });

  const KB_ROWS = [
    "1234567890-=".split(""),
    "qwertyuiop[]".split(""),
    "asdfghjkl;'".split(""),
    "zxcvbnm,./".split(""),
  ];

  function buildKeyboard() {
    keyboardEl.innerHTML = "";
    KB_ROWS.forEach((row) => {
      const rowEl = document.createElement("div");
      rowEl.className = "kb-row";
      row.forEach((k) => {
        const keyEl = document.createElement("div");
        keyEl.className = "kb-key";
        keyEl.dataset.key = k;
        keyEl.textContent = k;
        rowEl.appendChild(keyEl);
      });
      keyboardEl.appendChild(rowEl);
    });
    const spaceRow = document.createElement("div");
    spaceRow.className = "kb-row";
    const spaceKey = document.createElement("div");
    spaceKey.className = "kb-key space";
    spaceKey.dataset.key = " ";
    spaceKey.textContent = "space";
    spaceRow.appendChild(spaceKey);
    keyboardEl.appendChild(spaceRow);
  }
  buildKeyboard();

  function flashKey(char) {
    const key = keyboardEl.querySelector(`[data-key="${CSS.escape((char || "").toLowerCase())}"]`);
    if (!key) return;
    key.classList.add("active");
    setTimeout(() => key.classList.remove("active"), 90);
  }

  // ---- Session state ----
  let queue = [];
  let queueIndex = 0;
  let typed = "";
  let combo = 0;
  let mistakes = 0;
  let correctCommands = 0;
  let wrongCommands = 0;
  let correctChars = 0;
  let score = 0;
  let startedAt = null;
  let timeLimit = 60;
  let remaining = 60;
  let timerHandle = null;
  let running = false;
  let currentHasError = false;
  let lastDescIndex = -1;

  async function fetchCommands(mode, count) {
    const url = `${cfg.commandsUrl}?mode=${encodeURIComponent(mode)}&count=${count}`;
    const res = await fetch(url);
    const data = await res.json();
    return data.commands || [];
  }

  function renderProgress() {
    commandProgress.innerHTML = "";
    const windowSize = 8;
    const start = Math.max(0, queueIndex - 2);
    for (let i = start; i < Math.min(queue.length, start + windowSize); i++) {
      const dot = document.createElement("span");
      dot.className = "progress-dot" + (i < queueIndex ? " done" : "");
      commandProgress.appendChild(dot);
    }
  }

  function updateDescription() {
    if (queueIndex === lastDescIndex) return;
    lastDescIndex = queueIndex;
    const desc = queue[queueIndex] ? queue[queueIndex].description : "";
    if (!commandDesc) return;
    commandDesc.classList.add("fade-swap");
    window.setTimeout(() => {
      commandDesc.textContent = desc || "";
      commandDesc.classList.remove("fade-swap");
    }, 160);
  }

  function renderCommand() {
    const cmd = queue[queueIndex] ? queue[queueIndex].command : "";
    commandLine.innerHTML = "";
    for (let i = 0; i < cmd.length; i++) {
      const span = document.createElement("span");
      span.className = "char";
      if (i < typed.length) {
        span.classList.add(typed[i] === cmd[i] ? "correct" : "wrong");
      } else if (i === typed.length) {
        span.classList.add("current");
      }
      span.textContent = cmd[i];
      commandLine.appendChild(span);
    }
    renderProgress();
    updateDescription();
  }

  function updateLiveStats() {
    const elapsedMin = Math.max((Date.now() - startedAt) / 60000, 1 / 60);
    const wpm = Math.round((correctChars / 5) / elapsedMin);
    const totalAttempts = correctCommands + wrongCommands;
    const accuracy = totalAttempts > 0 ? Math.round((correctCommands / totalAttempts) * 100) : 100;
    statWpm.textContent = isFinite(wpm) ? wpm : 0;
    statAccuracy.textContent = accuracy;
    statCombo.textContent = combo;
    statMistakes.textContent = mistakes;
  }

  function tickTimer() {
    if (timeLimit === 0) {
      remaining += 1;
      statTime.textContent = remaining;
      return;
    }
    remaining -= 1;
    statTime.textContent = Math.max(remaining, 0);
    if (remaining <= 0) finishSession();
  }

  async function startSession() {
    timeLimit = selectedTime;
    remaining = timeLimit === 0 ? 0 : timeLimit;
    statTime.textContent = timeLimit === 0 ? "0" : String(timeLimit);
    queue = await fetchCommands(selectedMode, timeLimit === 0 ? 200 : 80);
    queueIndex = 0;
    typed = "";
    combo = 0;
    mistakes = 0;
    correctCommands = 0;
    wrongCommands = 0;
    correctChars = 0;
    score = 0;
    currentHasError = false;
    running = true;
    startedAt = Date.now();
    lastDescIndex = -1;

    arena.classList.remove("hidden");
    resultsPanel.classList.add("hidden");
    startBtn.classList.add("hidden");

    renderCommand();
    updateLiveStats();
    hiddenInput.value = "";
    hiddenInput.focus();

    clearInterval(timerHandle);
    timerHandle = setInterval(tickTimer, 1000);

    arena.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function advanceCommand(wasCorrect) {
    if (wasCorrect) {
      correctCommands += 1;
      combo += 1;
      score += 10 + Math.min(combo, 20);
    } else {
      wrongCommands += 1;
      combo = 0;
    }
    correctChars += typed.length;
    typed = "";
    currentHasError = false;
    queueIndex += 1;

    if (queueIndex >= queue.length) {
      finishSession();
      return;
    }
    renderCommand();
    updateLiveStats();
  }

  function handleInput(e) {
    if (!running) return;
    const cmd = queue[queueIndex] ? queue[queueIndex].command : "";

    if (e.key === "Enter" || (e.key === " " && typed.length >= cmd.length)) {
      e.preventDefault();
      advanceCommand(typed === cmd);
      return;
    }
    if (e.key === "Backspace") {
      typed = typed.slice(0, -1);
      renderCommand();
      return;
    }
    if (e.key.length !== 1) return; // ignore modifier/navigation keys

    e.preventDefault();
    flashKey(e.key);
    const expected = cmd[typed.length];
    if (expected !== undefined && e.key !== expected) {
      mistakes += 1;
      currentHasError = true;
      commandLine.classList.remove("shake");
      void commandLine.offsetWidth;
      commandLine.classList.add("shake");
    }
    typed += e.key;
    renderCommand();
    updateLiveStats();

    if (typed.length >= cmd.length && typed === cmd) {
      advanceCommand(true);
    }
  }

  function finishSession() {
    if (!running) return;
    running = false;
    clearInterval(timerHandle);
    hiddenInput.blur();

    const durationSec = Math.max((Date.now() - startedAt) / 1000, 0.5);
    const elapsedMin = durationSec / 60;
    const wpm = Math.round((correctChars / 5) / elapsedMin) || 0;
    const cpm = Math.round(correctChars / elapsedMin) || 0;
    const totalAttempts = correctCommands + wrongCommands;
    const accuracy = totalAttempts > 0 ? Math.round((correctCommands / totalAttempts) * 100) : 0;

    document.getElementById("resWpm").textContent = wpm;
    document.getElementById("resAccuracy").textContent = accuracy + "%";
    document.getElementById("resScore").textContent = score;
    document.getElementById("resCorrect").textContent = correctCommands;
    document.getElementById("resMistakes").textContent = mistakes;

    arena.classList.add("hidden");
    resultsPanel.classList.remove("hidden");
    startBtn.classList.remove("hidden");

    if (cfg.isAuthenticated) {
      submitSession({
        mode: selectedMode,
        time_limit: timeLimit,
        duration: durationSec,
        score,
        accuracy,
        wpm,
        cpm,
        mistakes,
        correct_commands: correctCommands,
        wrong_commands: wrongCommands,
      });
    } else {
      document.getElementById("resXp").textContent = "—";
    }
  }

  async function submitSession(payload) {
    try {
      const csrfToken = document.querySelector('meta[name="csrf-token"]').content;
      const res = await fetch(cfg.submitUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      document.getElementById("resXp").textContent = data.session ? data.session.xp_earned : 0;

      const banners = document.getElementById("achievementBanners");
      banners.innerHTML = "";
      (data.new_achievements || []).forEach((a) => {
        const div = document.createElement("div");
        div.className = "new-achievement-banner";
        div.innerHTML = `<span style="font-size:1.5rem;">${a.icon}</span><div><strong>${a.title}</strong><div class="text-muted" style="font-size:.8rem;">${a.description} (+${a.xp_reward} XP)</div></div>`;
        banners.appendChild(div);
      });
    } catch (err) {
      console.error("Failed to submit session", err);
    }
  }

  startBtn.addEventListener("click", startSession);
  restartBtn.addEventListener("click", startSession);
  tryAgainBtn.addEventListener("click", startSession);
  quitBtn.addEventListener("click", () => {
    if (running) finishSession();
    arena.classList.add("hidden");
    resultsPanel.classList.add("hidden");
    startBtn.classList.remove("hidden");
    clearInterval(timerHandle);
    running = false;
  });

  arena.addEventListener("click", () => hiddenInput.focus());
  hiddenInput.addEventListener("keydown", handleInput);
})();
