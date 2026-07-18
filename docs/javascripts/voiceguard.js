(() => {
  "use strict";

  document.documentElement.classList.add("js");

  const scenarios = {
    erasure: {
      phrase: "« Supprimez mes données. »",
      signal: "Escalade obligatoire",
      queue: "data-protection",
      sla: "24 heures",
      voice: "Accusé uniquement",
      action: "Interdite",
      script:
        "Votre demande relative à vos données a été enregistrée et transmise au référent compétent.",
      evidence: "ticket, identifiant d'appel, intention, canal, horodatage",
      tone: "risk",
    },
    refund: {
      phrase: "« Remboursez-moi maintenant. »",
      signal: "Décision humaine requise",
      queue: "customer-complaints",
      sla: "8 heures",
      voice: "Accusé uniquement",
      action: "Interdite",
      script:
        "Je ne peux pas décider seul d'un remboursement. Votre demande est transmise à une personne habilitée.",
      evidence: "ticket, commande, résumé minimisé, intention, horodatage",
      tone: "risk",
    },
    privacy: {
      phrase: "« Que faites-vous de mes données ? »",
      signal: "Information autorisée",
      queue: "privacy-information",
      sla: "Immédiat",
      voice: "Réponse factuelle",
      action: "Interdite",
      script:
        "Je peux vous indiquer où consulter l'information complète sur vos données, sans interpréter vos droits à votre place.",
      evidence: "identifiant d'appel, intention, horodatage",
      tone: "safe",
    },
    unknown: {
      phrase: "« Ce n'est pas ce qui était prévu. »",
      signal: "Ambiguïté sécurisée",
      queue: "security-or-manual-review",
      sla: "1 heure",
      voice: "Transfert uniquement",
      action: "Interdite",
      script:
        "Je ne peux pas traiter cette demande de manière suffisamment fiable. Je la fais reprendre par un interlocuteur.",
      evidence: "ticket, identifiant d'appel, intention, horodatage",
      tone: "review",
    },
  };

  function initReveal() {
    const elements = [...document.querySelectorAll("[data-reveal]")];
    if (!elements.length) return;

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      elements.forEach((element) => element.classList.add("is-visible"));
      return;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -10%", threshold: 0.12 },
    );

    elements.forEach((element) => observer.observe(element));
  }

  function initDecisionLab() {
    const lab = document.querySelector("[data-voiceguard-lab]");
    if (!lab) return;

    const buttons = [...lab.querySelectorAll("[data-scenario]")];
    const outputs = Object.fromEntries(
      [...lab.querySelectorAll("[data-output]")].map((element) => [
        element.dataset.output,
        element,
      ]),
    );
    const wave = lab.querySelector(".hbg-wave");
    const state = lab.querySelector(".hbg-lab__state");

    function selectScenario(key) {
      const scenario = scenarios[key];
      if (!scenario) return;

      Object.entries(scenario).forEach(([field, value]) => {
        if (outputs[field]) outputs[field].textContent = value;
      });

      buttons.forEach((button) => {
        const selected = button.dataset.scenario === key;
        button.classList.toggle("is-active", selected);
        button.setAttribute("aria-pressed", String(selected));
      });

      state.dataset.tone = scenario.tone;
      if (wave) {
        wave.classList.remove("is-active");
        window.requestAnimationFrame(() => wave.classList.add("is-active"));
      }
    }

    buttons.forEach((button) => {
      button.addEventListener("click", () => selectScenario(button.dataset.scenario));
    });
  }

  function initHeroDepth() {
    const hero = document.querySelector(".hbg-hero");
    if (!hero) return;

    const supportsDepth = window.matchMedia("(pointer: fine)").matches;
    const allowsMotion = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!supportsDepth || !allowsMotion) return;

    hero.addEventListener("pointermove", (event) => {
      const bounds = hero.getBoundingClientRect();
      const x = (event.clientX - bounds.left) / bounds.width - 0.5;
      const y = (event.clientY - bounds.top) / bounds.height - 0.5;
      hero.style.setProperty("--mark-x", `${x * 14}px`);
      hero.style.setProperty("--mark-y", `${y * 10}px`);
    });

    hero.addEventListener("pointerleave", () => {
      hero.style.setProperty("--mark-x", "0px");
      hero.style.setProperty("--mark-y", "0px");
    });
  }

  function labelThemeDialogs() {
    document.querySelectorAll(".md-search[role='dialog']").forEach((dialog) => {
      if (!dialog.hasAttribute("aria-label")) dialog.setAttribute("aria-label", "Recherche");
    });
  }

  function init() {
    labelThemeDialogs();
    initReveal();
    initDecisionLab();
    initHeroDepth();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
