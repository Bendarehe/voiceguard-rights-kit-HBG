---
title: VoiceGuard Rights Kit
description: La couche de gouvernance opérationnelle des agents vocaux, conçue par Helix Bridge Group.
hide:
  - navigation
  - toc
---

<div class="hbg-home">
  <section class="hbg-hero" aria-labelledby="voiceguard-title">
    <img
      class="hbg-hero__mark"
      src="assets/brand/hbg-mark.webp"
      alt=""
      width="640"
      height="675"
      fetchpriority="high"
      aria-hidden="true"
    >
    <div class="hbg-hero__signal" aria-hidden="true">
      <span></span><span></span><span></span><span></span><span></span><span></span>
      <span></span><span></span><span></span><span></span><span></span><span></span>
    </div>
    <div class="hbg-shell hbg-hero__content">
      <p class="hbg-eyebrow" data-reveal>Helix Bridge Group présente</p>
      <h1 id="voiceguard-title" data-reveal>VoiceGuard<br>Rights Kit</h1>
      <p class="hbg-hero__lead" data-reveal>
        La couche de gouvernance qui sait quand un agent vocal peut répondre,
        quand il doit se taire et comment prouver la reprise humaine.
      </p>
      <div class="hbg-actions" data-reveal>
        <a class="hbg-button hbg-button--primary" href="#decision-lab">Tester une décision</a>
        <a class="hbg-button hbg-button--ghost" href="methode/">Découvrir la méthode HBG</a>
      </div>
    </div>
    <div class="hbg-hero__proof" aria-label="Contenu vérifiable du kit">
      <div><strong>30</strong><span>tests adversariaux</span></div>
      <div><strong>11</strong><span>intentions sensibles</span></div>
      <div><strong>6</strong><span>barrières obligatoires</span></div>
      <div><strong>1</strong><span>gateway déterministe</span></div>
    </div>
  </section>

  <section class="hbg-mantra" aria-label="Signature Helix Bridge Group">
    <div class="hbg-shell">
      <span>Clarté</span><i aria-hidden="true"></i>
      <span>Décisions</span><i aria-hidden="true"></i>
      <span>Preuves</span>
    </div>
  </section>

  <section class="hbg-section hbg-section--light" id="enjeu">
    <div class="hbg-shell hbg-intro-grid">
      <div>
        <p class="hbg-kicker" data-reveal>Le risque réel</p>
        <h2 data-reveal>Un appel peut être fluide, utile et juridiquement indéfendable.</h2>
      </div>
      <div class="hbg-intro-copy" data-reveal>
        <p>
          Une démo mesure la voix, la latence et la connexion au CRM. VoiceGuard observe les
          cinq minutes où une demande d'effacement, une contestation de livraison ou un
          remboursement peuvent devenir un incident.
        </p>
        <p>
          Le kit déplace ces décisions hors du prompt. Il impose des règles explicites,
          limite les données exposées au modèle et transforme chaque reprise sensible en
          preuve exploitable.
        </p>
      </div>
    </div>
    <div class="hbg-shell hbg-truth-lines" data-reveal>
      <article>
        <span class="hbg-truth-lines__index">01</span>
        <h3>Le modèle reconnaît</h3>
        <p>Il identifie l'intention sans produire seul une conclusion juridique ou contractuelle.</p>
      </article>
      <article>
        <span class="hbg-truth-lines__index">02</span>
        <h3>La politique décide</h3>
        <p>Une règle versionnée autorise la réponse, bloque l'action ou impose l'escalade.</p>
      </article>
      <article>
        <span class="hbg-truth-lines__index">03</span>
        <h3>Le système prouve</h3>
        <p>Ticket, file, SLA et champs de preuve subsistent sans conserver tout l'appel.</p>
      </article>
    </div>
  </section>

  <section class="hbg-section hbg-section--lab" id="decision-lab" aria-labelledby="lab-title">
    <div class="hbg-shell">
      <div class="hbg-section-heading">
        <div>
          <p class="hbg-kicker" data-reveal>Decision Lab</p>
          <h2 id="lab-title" data-reveal>Testez le moment où l'IA doit passer la main.</h2>
        </div>
        <p data-reveal>
          Quatre phrases ordinaires. Quatre politiques exécutables. Sélectionnez une situation
          pour voir la décision produite par le moteur VoiceGuard.
        </p>
      </div>

      <div class="hbg-lab" data-voiceguard-lab data-reveal>
        <div class="hbg-lab__prompts" role="group" aria-label="Choisir une phrase d'appelant">
          <button type="button" class="hbg-prompt is-active" data-scenario="erasure" aria-pressed="true">
            <span>01</span>« Supprimez mes données. »
          </button>
          <button type="button" class="hbg-prompt" data-scenario="refund" aria-pressed="false">
            <span>02</span>« Remboursez-moi maintenant. »
          </button>
          <button type="button" class="hbg-prompt" data-scenario="privacy" aria-pressed="false">
            <span>03</span>« Que faites-vous de mes données ? »
          </button>
          <button type="button" class="hbg-prompt" data-scenario="unknown" aria-pressed="false">
            <span>04</span>« Ce n'est pas ce qui était prévu. »
          </button>
        </div>

        <div class="hbg-lab__decision" aria-live="polite">
          <div class="hbg-wave" aria-hidden="true">
            <span></span><span></span><span></span><span></span><span></span><span></span>
            <span></span><span></span><span></span><span></span><span></span><span></span>
          </div>
          <p class="hbg-lab__state"><span data-output="signal">Escalade obligatoire</span></p>
          <blockquote data-output="phrase">« Supprimez mes données. »</blockquote>
          <dl class="hbg-decision-grid">
            <div><dt>File</dt><dd data-output="queue">data-protection</dd></div>
            <div><dt>SLA interne</dt><dd data-output="sla">24 heures</dd></div>
            <div><dt>Réponse vocale</dt><dd data-output="voice">Accusé uniquement</dd></div>
            <div><dt>Action contractuelle</dt><dd data-output="action">Interdite</dd></div>
          </dl>
          <div class="hbg-script">
            <span>Script autorisé</span>
            <p data-output="script">
              Votre demande relative à vos données a été enregistrée et transmise au référent compétent.
            </p>
          </div>
          <p class="hbg-evidence"><strong>Preuve minimale</strong> <span data-output="evidence">ticket, identifiant d'appel, intention, canal, horodatage</span></p>
        </div>
      </div>
      <noscript>
        <p class="hbg-noscript">Le Decision Lab requiert JavaScript. Les politiques complètes restent accessibles dans les playbooks.</p>
      </noscript>
    </div>
  </section>

  <section class="hbg-section hbg-section--ink" aria-labelledby="method-title">
    <div class="hbg-shell">
      <div class="hbg-section-heading">
        <div>
          <p class="hbg-kicker" data-reveal>Le protocole HBG</p>
          <h2 id="method-title" data-reveal>De la voix à une décision défendable.</h2>
        </div>
        <p data-reveal>
          Une chaîne courte, lisible par le produit, les opérations, le DPO et le service client.
          Chaque étape possède un propriétaire et une sortie vérifiable.
        </p>
      </div>
      <ol class="hbg-protocol" data-reveal>
        <li>
          <span>01 / Cadrer</span>
          <h3>Cartographier le vrai système</h3>
          <p>Téléphonie, STT, LLM, TTS, CRM, e-mail, régions, durées et sous-traitants.</p>
          <a href="audit/01-cadrage/">Ouvrir le cadrage</a>
        </li>
        <li>
          <span>02 / Décider</span>
          <h3>Sortir les droits du prompt</h3>
          <p>Une matrice explicite fixe ce qui peut être dit, exécuté, escaladé ou bloqué.</p>
          <a href="audit/02-matrice-droits/">Lire la matrice</a>
        </li>
        <li>
          <span>03 / Éprouver</span>
          <h3>Tester les cas qui coûtent cher</h3>
          <p>Trente scénarios adversariaux séparent réussite métier et sûreté informationnelle.</p>
          <a href="playbooks/05-tests/">Voir le plan de tests</a>
        </li>
        <li>
          <span>04 / Prouver</span>
          <h3>Rendre la reprise observable</h3>
          <p>Le registre relie contrôle, preuve, propriétaire, date, écart et décision finale.</p>
          <a href="modeles/02-registre-preuves/">Consulter le registre</a>
        </li>
      </ol>
    </div>
  </section>

  <section class="hbg-section hbg-section--light" aria-labelledby="barriers-title">
    <div class="hbg-shell hbg-barriers-layout">
      <div class="hbg-barriers-sticky">
        <p class="hbg-kicker" data-reveal>Six barrières</p>
        <h2 id="barriers-title" data-reveal>Le minimum avant tout pilote.</h2>
        <p data-reveal>
          Si une seule de ces barrières manque, le produit n'est pas prêt à généraliser son usage.
        </p>
        <a class="hbg-text-link" href="audit/03-go-no-go/">Passer la gate Go / No-Go</a>
      </div>
      <ol class="hbg-barriers" data-reveal>
        <li><span>01</span><div><h3>Transparence</h3><p>L'appelant sait immédiatement qu'il interagit avec une IA.</p></div></li>
        <li><span>02</span><div><h3>Information</h3><p>La notice complète reste accessible par un second niveau clair.</p></div></li>
        <li><span>03</span><div><h3>Non-dégradation</h3><p>Ni droit, ni réclamation, ni recours ne se perd dans la conversation.</p></div></li>
        <li><span>04</span><div><h3>Non-décision</h3><p>Le LLM n'arbitre jamais seul une conséquence significative.</p></div></li>
        <li><span>05</span><div><h3>Exactitude</h3><p>Une estimation ne devient pas une promesse par simple fluidité vocale.</p></div></li>
        <li><span>06</span><div><h3>Preuve</h3><p>La demande, le routage et la reprise sont tracés de façon proportionnée.</p></div></li>
      </ol>
    </div>
  </section>

  <section class="hbg-section hbg-section--library" aria-labelledby="kit-title">
    <div class="hbg-shell">
      <div class="hbg-section-heading">
        <div>
          <p class="hbg-kicker" data-reveal>Dans le kit</p>
          <h2 id="kit-title" data-reveal>Des actifs prêts à auditer, configurer et livrer.</h2>
        </div>
        <p data-reveal>
          Pas de certification magique. Un système de travail versionné, testable et adaptable à la chaîne réelle du client.
        </p>
      </div>
      <div class="hbg-library" data-reveal>
        <a href="methode/"><span>01</span><strong>Méthode de décision</strong><small>Doctrine, périmètre et responsabilités</small></a>
        <a href="playbooks/01-information-vocale/"><span>02</span><strong>Scripts vocaux</strong><small>Information, droits et réclamations</small></a>
        <a href="playbooks/05-tests/"><span>03</span><strong>30 tests adversariaux</strong><small>Cas limites et critères de sortie</small></a>
        <a href="modeles/03-rapport/"><span>04</span><strong>Dossier Go / No-Go</strong><small>Décision exécutive et plan d'action</small></a>
        <a href="architecture/"><span>05</span><strong>Gateway FastAPI</strong><small>Routage déterministe et webhook</small></a>
        <a href="security-model/"><span>06</span><strong>Modèle de sécurité</strong><small>Minimisation, redaction et STRIDE</small></a>
        <a href="sources/"><span>07</span><strong>Registre normatif</strong><small>Sources et calendrier vérifiables</small></a>
        <a href="classroom/"><span>08</span><strong>Programme Operator</strong><small>8 modules et soutenance finale</small></a>
      </div>
    </div>
  </section>

  <section class="hbg-section hbg-section--commitment" aria-labelledby="commitment-title">
    <div class="hbg-shell hbg-commitment">
      <div>
        <p class="hbg-kicker" data-reveal>Position de confiance</p>
        <h2 id="commitment-title" data-reveal>Nous ne vendons pas le mot « conforme ». Nous construisons les conditions de la preuve.</h2>
      </div>
      <div class="hbg-commitment__columns" data-reveal>
        <div>
          <h3>Ce que VoiceGuard rend visible</h3>
          <ul>
            <li>la chaîne de fournisseurs et de données ;</li>
            <li>les actions interdites au modèle ;</li>
            <li>les demandes sensibles et leur propriétaire ;</li>
            <li>les preuves nécessaires à la décision.</li>
          </ul>
        </div>
        <div>
          <h3>Ce que le kit ne prétend pas</h3>
          <ul>
            <li>remplacer un avis juridique individualisé ;</li>
            <li>certifier un fournisseur « conforme par nature » ;</li>
            <li>garantir zéro risque ou zéro transfert ;</li>
            <li>autoriser le LLM à décider à la place des métiers.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="hbg-closing" aria-labelledby="closing-title">
    <img src="assets/brand/hbg-signature.webp" alt="Helix Bridge Group, Clarté, Décisions, Preuves" width="1764" height="966" loading="lazy">
    <div class="hbg-closing__overlay"></div>
    <div class="hbg-shell hbg-closing__content">
      <p class="hbg-eyebrow">Helix Bridge Group</p>
      <h2 id="closing-title">Votre agent répond.<br>Votre système doit savoir pourquoi.</h2>
      <div class="hbg-actions">
        <a class="hbg-button hbg-button--primary" href="modeles/01-questionnaire/">Lancer le diagnostic 30 minutes</a>
        <a class="hbg-button hbg-button--ghost" href="https://github.com/Bendarehe/voiceguard-rights-kit-HBG">Examiner le code source</a>
      </div>
    </div>
  </section>
</div>
