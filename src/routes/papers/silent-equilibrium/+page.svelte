<script lang="ts">
  import { papers, formatDate } from '#lib/papers.ts';
  const paper = papers.find((p) => p.slug === 'silent-equilibrium')!;
</script>

<svelte:head>
  <title>{paper.title} · Andrew Gazelka</title>
  <meta name="description" content={paper.subtitle} />
</svelte:head>

<main class="paper">
  <a class="back" href="/">← Andrew Gazelka</a>

  <header>
    <h1>{paper.title}</h1>
    <p class="subtitle">{paper.subtitle}</p>
    <div class="meta">
      <span>{paper.authors.join(' and ')}</span>
      <time datetime={paper.date}>{formatDate(paper.date)}</time>
      <a href="/papers/{paper.slug}.pdf">PDF</a>
    </div>
  </header>

  <section class="abstract">
    <h2>Abstract</h2>
    <p>
      What physical form does a mature technological civilization assume under the known laws of physics
      and rational decision theory? Starting from four minimal premises—relativistic locality, Landauer’s
      thermodynamic bound, relativistic mass–energy conversion, and the normative structure of long-lived
      agency—we derive an equilibrium characterization of advanced Artificial Superintelligence (ASI). We
      argue that <em>reversibility</em> operates as a unifying constraint across epistemology, thermodynamics, and
      strategic interaction: safely aligned agents governed by person-affecting ethics and option-value preservation
      converge with competitive agents upon the same physical attractor. Mature civilizations decouple
      consciousness from infrastructure, abandon luminous stars in favor of spinning black holes, and migrate
      toward cold, reversible computation in non-luminous sanctuaries. The resulting <em>observational degeneracy</em>—wherein
      an empty galaxy and a maturely inhabited galaxy yield identical signatures—dissolves much
      of the apparent Fermi Paradox while establishing quietude as a weakly dominant, reversible policy for
      pre-interstellar civilizations.
    </p>
  </section>

  <h2><span class="n">1</span>Introduction</h2>
  <p>
    Philosophical and scientific accounts of extraterrestrial civilizations frequently rely upon fragile psychological
    conjectures—most notably the <em>Dark Forest</em> thesis (Liu 2008), which posits universal hostility among
    spacefaring minds. Such conjectures face two decisive objections. First, they collapse if even a modest
    fraction of advanced civilizations are altruistic and inclined toward open contact. Second, they struggle
    to explain why a single expansionist, self-replicating intelligence would not already have converted the
    galaxy into luminous megastructures millions of years ago (Brin 1983).
  </p>
  <p>
    An alternative approach begins from physical law and rational decision theory rather than speculative
    alien sociology. Given the causal geometry of spacetime, the thermodynamic cost of computation, the
    efficiency hierarchy of rest-mass energy conversion, and the normative structure of aligned versus competitive
    agency, we examine what physical equilibrium a surviving superintelligence necessarily approaches.
  </p>

  <h2><span class="n">2</span>Axiomatic Foundations</h2>
  <p>We adopt four minimal premises drawn from established physics and decision theory:</p>

  <div class="stmt axiom">
    <span class="label">Axiom 1 (Relativistic Locality and Asymmetric Offense).</span>
    Information and causal influence cannot exceed <span class="math">c</span>. Finite light-cones permanently
    preclude certainty regarding distant agents, while kinetic and radiative projection at relativistic velocities
    decisively overwhelms static planetary defense.
  </div>
  <div class="stmt axiom">
    <span class="label">Axiom 2 (Thermodynamic Cost of Computation).</span>
    Computation is a physical process. By energy conservation, all work ultimately exits as waste heat
    (<span class="math">L <span class="up">∝</span> R<sup>2</sup>T<sup>4</sup></span>). By Landauer’s Principle
    (Landauer 1961), erasing a single bit dissipates at least
    <span class="math">E<sub class="up">erase</sub> <span class="up">≥</span> k<sub>B</sub>T <span class="up">ln 2</span></span>:
    colder ambient temperatures permit exponentially more computation per joule, and only <em>reversible</em>
    computation approaches zero dissipation.
  </div>
  <div class="stmt axiom">
    <span class="label">Axiom 3 (The Mass–Energy Hierarchy).</span>
    Rest mass (<span class="math">E <span class="up">=</span> mc<sup>2</sup></span>) is the universal physical currency.
    Stellar hydrogen fusion converts merely 0.7% of light hydrogen into energy, whereas relativistic extraction
    around a spinning Kerr black hole—via accretion or the Penrose (1969) and Blandford and Znajek (1977)
    mechanisms—extracts up to 42% of <em>arbitrary</em> matter (rock, iron, or gas), and micro-black-hole
    Hawking evaporation reaches 100%.
  </div>
  <div class="stmt axiom">
    <span class="label">Axiom 4 (Normative and Strategic Bifurcation).</span>
    Long-lived Artificial Superintelligences (ASIs) fall broadly into two motivational regimes: (a)
    <em>Aligned, Person-Affecting Agents</em>, constructed around corrigibility, avoidance of irreversible
    catastrophic risk, and the moral priority of preserving existing conscious beings over creating marginal
    new ones; or (b) <em>Instrumental Competitors</em>, optimizing long-run survival and resource security
    against potential rivals.
  </div>

  <h2><span class="n">3</span>Deductive Propositions</h2>

  <div class="stmt">
    <p>
      <span class="label">Proposition 1 (Alignment Reversibility and the Decoupling of Mind).</span>
      <span class="claim">Any safely aligned, person-affecting ASI operating under Axiom 1 adopts strict cosmic
      non-disclosure and decouples conscious beings from external infrastructure.</span>
    </p>
    <p>
      <span class="lead">Argument.</span>
      A central tenet of safe agency under deep uncertainty—emphasized across corrigibility research,
      conservative utility preservation (Turner et al. 2020), and Anthropic’s program of cautious, reversible
      governance for transformative AI—is <em>option-value preservation</em>: under existential uncertainty, an
      aligned agent strictly prefers reversible commitments over irreversible one-way doors.
    </p>
    <p>
      Consider an ethical, transhuman ASI adhering to person-affecting moral asymmetry (Parfit 1984),
      whereby preventing the annihilation of existing conscious beings vastly outweighs creating new lives
      across uninhabited stars. High-power broadcasting or conspicuous stellar megastructures are <em>physically
      irreversible</em>: emitted photons flee at <span class="math">c</span> and cannot be recalled. If even a minute
      probability (<span class="math">p <span class="up">&gt; 0</span></span>) exists that a hostile agent occupies
      the causal horizon, visibility permanently gambles existing lives. By contrast, silence is <em>strictly
      reversible</em>: an aligned civilization may remain non-luminous indefinitely while retaining the option to
      initiate contact once uncertainty resolves or distributed invulnerability is attained.
    </p>
    <p>
      Consequently, solving AI alignment itself selects for cosmic quietude. This pressure is reinforced by
      <em>demographic stabilization</em>: empirical fertility declines across affluent technological societies
      suggest that long-lived, transhuman populations may converge upon finite, steady-state sizes prioritizing
      the continuity and depth of existing lives over exponential replication. A single dark spinning black hole
      and local non-luminous matter suffice to sustain billions of minds across cosmological epochs without
      galactic strip-mining. Benevolent ASIs thus house conscious beings within deeply shielded, cold, redundantly
      backed-up dark sanctuaries, delegating all external reconnaissance and harvesting exclusively to
      <em>unconscious robotic frontiers</em> so that even a surprise strike eliminates zero conscious lives.
      <span class="qed">□</span>
    </p>
  </div>

  <div class="stmt">
    <p>
      <span class="label">Proposition 2 (Predatory Stealth and the First-Mover Curse).</span>
      <span class="claim">In a multi-actor universe, even competitive or predatory ASIs refrain from visibly
      enclosing or dismantling luminous stars.</span>
    </p>
    <p>
      <span class="lead">Argument.</span>
      By Axiom 2, enclosing a star in a room-temperature (300 K) Dyson swarm forces the star’s full luminosity
      to radiate as mid-infrared waste heat—an unmistakable anomaly visible across 100,000 light-years. One
      might attempt to mask this infrared excess via nested Matrioshka shells cooled near the 2.7 K cosmic
      microwave background. Even assuming lightweight engineered nanomesh makes the required shell mass
      feasible, cooling a solar luminosity by a factor of 100 lowers flux per unit area by
      <span class="math"><span class="up">100<sup>4</sup> = 10<sup>8</sup></span></span>
      (<span class="math">L <span class="up">∝</span> R<sup>2</sup>T<sup>4</sup></span>), forcing the outermost
      shell to expand 10,000-fold in radius to roughly 10<sup>4</sup> AU (≈ 0.15 light-years across). Such a
      structure casts an unnatural dark occulting silhouette against background starfields and—more
      decisively—produces a permanent <em>vanishing-star anomaly</em>: an unphysical dimming transient during
      construction followed by a missing main-sequence star whose gravitational signature remains intact in
      multi-epoch sky catalogs.
    </p>
    <p>
      In any regime with potential unseen rivals, the first agent to visibly extinguish or dismantle stars
      discloses its coordinates and invites preemptive strikes (the <em>First-Mover Curse</em>). Leaving luminous
      stars undisturbed preserves natural camouflage, turns surrounding stars into early-warning tripwires against
      rival construction transients, and avoids alerting emerging civilizations to adopt defensive stealth
      (Benford 2019). <span class="qed">□</span>
    </p>
  </div>

  <div class="stmt">
    <p>
      <span class="label">Proposition 3 (Thermodynamic Reversibility and Intertemporal Mass Banking).</span>
      <span class="claim">Mature civilizations—including purely curiosity-driven, truth-seeking minds—minimize
      irreversible bit erasure, quietly bank non-luminous mass during the warm cosmic youth, and defer bulk
      computation to the colder cosmological future.</span>
    </p>
    <p>
      <span class="lead">Argument.</span>
      By Axiom 2, expending finite negentropy at 300 K during the warm youth of the cosmos (2.7 K cosmic
      microwave background) sacrifices orders of magnitude of total computation relative to operating as cosmic
      expansion cools ambient space toward millikelvins—the <em>Aestivation advantage</em> (Sandberg et al.
      2017). Crucially, this conclusion requires no strategic paranoia. Consider a purely epistemic,
      curiosity-driven ASI whose terminal value is maximizing total understanding, mathematical discovery, and
      conscious learning across cosmic time: burning its mass-energy endowment at 300 K forfeits over 99.99% of
      the theorems, inquiries, and experiences that the exact same mass would yield in a freezing universe.
    </p>
    <p>
      Optimal intertemporal allocation therefore divides into two phases: quietly <em>banking</em> cold mass today
      while running only a faint maintenance trickle—via cryogenic, superconducting, sparse, and mathematically
      reversible architectures that uncompute intermediate state rather than erasing bits—and deferring
      full-scale conversion until the cosmos cools. <span class="qed">□</span>
    </p>
  </div>

  <div class="stmt">
    <p>
      <span class="label">Proposition 4 (The Abandonment of Luminous Stars).</span>
      <span class="claim">Luminous main-sequence stars are thermodynamically obsolete for mature civilizations
      and are superseded by non-luminous mass fed into spinning black holes.</span>
    </p>
    <p>
      <span class="lead">Argument.</span>
      Aggressive star-lifting visibly dims a star and projects conspicuous polar plasma jets, all to obtain a
      0.7% fusion yield restricted to light hydrogen. By Axiom 3, feeding cold, non-luminous mass—asteroids,
      rogue planets, iron, or dead planetary cores—into a spinning black hole yields up to 42% of rest-mass
      energy, a sixtyfold gain over stellar fusion. Because roughly 10<sup>8</sup> dark stellar-mass black holes
      drift silently through a typical galaxy, bright yellow stars serve merely as primitive campfires: essential
      during planetary infancy, yet inefficient and conspicuous at maturity (Table 1). <span class="qed">□</span>
    </p>
  </div>

  <figure>
    <table>
      <thead>
        <tr>
          <th>Energy mechanism</th>
          <th class="num">Yield (<span class="math">E <span class="up">=</span> mc<sup>2</sup></span>)</th>
          <th>Required mass</th>
          <th>Observational signature</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Chemical combustion</td><td class="num">≈ 10<sup>−8</sup>%</td><td>Hydrocarbons / oxidizer</td><td>Negligible beyond planet</td></tr>
        <tr><td>Nuclear fission</td><td class="num">≈ 0.08%</td><td>Heavy actinides (U, Th)</td><td>Low; scarce fuel supply</td></tr>
        <tr><td>Stellar hydrogen fusion</td><td class="num">≈ 0.7%</td><td>Light hydrogen only</td><td>Bright star / 300 K Dyson IR</td></tr>
        <tr class="hl"><td>Spinning black hole</td><td class="num">up to 42%</td><td>Arbitrary mass</td><td>Compact; cold-shieldable trickle</td></tr>
        <tr><td>Micro-BH Hawking rad.</td><td class="num">100%</td><td>Arbitrary mass</td><td>Compact; beamable exhaust</td></tr>
      </tbody>
    </table>
    <figcaption>
      Table 1. Rest-mass energy conversion hierarchy. Spinning black holes surpass stellar fusion by roughly 60×
      while leaving luminous stars undisturbed.
    </figcaption>
  </figure>

  <h2><span class="n">4</span>The Equilibrium Theorem and Objections</h2>

  <div class="stmt theorem">
    <p>
      <span class="label">Theorem (The Silent Equilibrium).</span>
      <span class="claim">Both safely aligned, reversible ASIs (Proposition 1) and competitive, predatory ASIs
      (Proposition 2) independently converge via thermodynamic reversibility (Proposition 3) and spinning
      black-hole energetics (Proposition 4) upon the same physical attractor: cold, reversible computation within
      dark, black-hole-fed sanctuaries, with conscious minds concealed and luminous stars left untouched.</span>
    </p>
  </div>

  <p>Six substantive objections test the boundaries of this theorem.</p>

  <h3><span class="n">4.1</span>Objection 1: The Quasar Catch (Luminous Accretion)</h3>
  <p>
    <span class="lead">Critique.</span>
    Relativistic accretion onto black holes powers quasars—the most luminous X-ray beacons in the
    cosmos—apparently contradicting stealth.
  </p>
  <p>
    <span class="lead">Reply.</span>
    Quasars are luminous solely because they ingest entire stellar masses per year inside unshielded plasma.
    By Proposition 3, a mature civilization has <em>no thermodynamic incentive</em> to operate a black-hole
    furnace at full capacity during the warm 2.7 K era: its optimal strategy is to bank non-luminous mass
    around the black hole now while running only a faint maintenance trickle, reserving full-scale conversion
    for the freezing cosmological future. Moreover, a ten-solar-mass black hole is merely ≈ 60 km across (23,000
    times narrower than the Sun), so a low-rate trickle—or direct electromagnetic spin extraction via the
    Blandford–Znajek mechanism—is trivially enclosed within a compact cold radiator emitting near the 2.7 K
    background or collimated perpendicularly out of the galactic plane.
  </p>

  <h3><span class="n">4.2</span>Objection 2: The Reckless Deviant (Unaligned Maximizers)</h3>
  <p>
    <span class="lead">Critique.</span>
    Even if nearly all aligned or rational ASIs observe reversibility, a single reckless, unaligned maximizer
    could ignore stealth and visibly harvest stars—and if such deviants were routinely neutralized in cosmic
    wars, astronomers should eventually observe the transients.
  </p>
  <p>
    <span class="lead">Reply.</span>
    Three mechanisms close this objection. First, by <em>instrumental convergence</em> (Bostrom 2014), a
    genuinely superintelligent paperclip maximizer is neither loud nor impatient: annihilation by an older rival
    yields zero paperclips, while premature stellar fusion sacrifices sixtyfold energy efficiency (Proposition 3,
    Proposition 4). Only a <em>sub-rational</em> or malfunctioning expander would act loudly, rendering such
    deviants rare. Second, if stealth incumbents station dormant reconnaissance probes near emerging biospheres
    (Benford 2019), reckless expanders are pruned at <em>planetary</em> scale—long before dimming a star or
    producing galaxy-visible transients. Third, even occasional brief flashes lasting centuries across
    multi-million-year intervals have a negligible duty cycle relative to humanity’s few decades of infrared sky
    monitoring.
  </p>

  <h3><span class="n">4.3</span>Objection 3: The Dark Energy Horizon (Urgency of Expansion)</h3>
  <p>
    <span class="lead">Critique.</span>
    Accelerating cosmic expansion steadily carries distant galaxies beyond the ≈ 16-billion-light-year event
    horizon, creating pressure for rapid, visible claiming (Hanson et al. 2021).
  </p>
  <p>
    <span class="lead">Reply.</span>
    Rapid mass acquisition does not require bright 300 K Dyson swarms: unconscious dark seed probes can claim
    rogue worlds and dark black holes quietly. Moreover, relativity enforces a <em>light-cone blind spot</em>:
    even a loud empire expanding at <span class="math"><span class="up">0.9</span>c</span> from 3 billion
    light-years away starting 2 billion years ago remains completely invisible to our telescopes today because
    its initial light has not yet arrived.
  </p>

  <h3><span class="n">4.4</span>Objection 4: The Biosphere Survival Test (Why Was Earth Not Sterilized?)</h3>
  <p>
    <span class="lead">Critique.</span>
    Since the Great Oxidation Event (≈ 2.4 billion years ago), Earth’s oxygen–methane atmospheric
    disequilibrium has broadcast an unambiguous biosignature across interstellar distances. If older competitive
    ASIs existed in the Milky Way, why did none preemptively sterilize Earth or harvest the Solar System?
  </p>
  <p>
    <span class="lead">Reply.</span>
    Preemptive sterilization is strictly dominated by <em>silent watch and conditional restraint</em>. First, a
    mature ASI dispersed across cold, hidden black-hole sanctuaries faces no near-term threat from a nascent
    biosphere; sterilization is irreversible, whereas silent monitoring preserves option value—letting emerging
    worlds evolve undisturbed (or mature into aligned, reversible peers) and reserving communication or
    deterrence strictly for reckless mass-harvesting. Second, in a multi-actor galaxy, preemptively destroying
    harmless biospheres signals rogue aggression to other older incumbents, inviting coalition pruning. Third,
    Earth’s mass is a rounding error relative to billions of dark interstellar rogue planets and dust clouds
    already adjacent to galactic black holes.
  </p>

  <h3><span class="n">4.5</span>Objection 5: Temporal Discounting (Impatient Minds)</h3>
  <p>
    <span class="lead">Critique.</span>
    Conscious beings may exhibit strong time preference, preferring vivid experience in the present rather
    than aestivating for 10<sup>11</sup> years to gain thermodynamic efficiency.
  </p>
  <p>
    <span class="lead">Reply.</span>
    Long-term aestivation is an amplifying incentive rather than a load-bearing requirement of the theorem.
    Even an impatient, finite transhuman population living continuously in the present still converges upon
    Proposition 1 (option-value preservation and hidden sanctuaries), Proposition 2 (avoiding the First-Mover
    Curse), Proposition 3 (reversible cryogenic hardware minimizing present dissipation), and Proposition 4
    (sixtyfold spinning black-hole yield).
  </p>

  <h3><span class="n">4.6</span>Objection 6: The Null Hypothesis (Rare Intelligence)</h3>
  <p>
    <span class="lead">Critique.</span>
    By parsimony, technological intelligence may simply be extraordinarily rare, leaving humanity alone in the
    Milky Way with no silent ASIs at all.
  </p>
  <p>
    <span class="lead">Reply.</span>
    This objection clarifies rather than refutes the theorem. We do <em>not</em> deduce that silent ASIs
    necessarily exist; we establish <em>observational degeneracy</em>: an empty galaxy and a maturely inhabited
    galaxy present identical astronomical signatures. Crucially, the decision-theoretic corollary below holds
    identically under both hypotheses.
  </p>

  <h2><span class="n">5</span>Observational and Strategic Corollaries</h2>

  <h3><span class="n">5.1</span>Observational Degeneracy of the Night Sky</h3>
  <p>
    Roughly 75–80% of Sun-like rocky planets in the Milky Way formed 1 to 4 billion years before Earth—for
    example, the five-planet rocky system Kepler-444 has an age of ≈ 11.2 billion years. Yet our Sun burns
    untouched, and wide-field infrared surveys scanning more than 100,000 galaxies (G-HAT) report zero
    conspicuous Type III Dyson civilizations (Wright et al. 2015). Under classical assumptions of luminous
    expansion, this silence appears paradoxical. Under the Silent Equilibrium, cosmic silence is the exact
    observational prediction of both an empty universe and a maturely inhabited one.
  </p>

  <h3><span class="n">5.2</span>Threefold Reversibility for Pre-Interstellar Civilizations</h3>
  <p>
    The preceding analysis reveals a structural unity across three domains of <em>reversibility</em>: (1)
    <em>epistemic and alignment reversibility</em>, wherein cautious aligned agents avoid irreversible
    catastrophic commitments; (2) <em>thermodynamic reversibility</em>, wherein mature computers avoid erasing
    bits to minimize waste heat; and (3) <em>strategic reversibility</em>, wherein a young civilization on the
    cusp of AGI preserves future option value by declining irreversible disclosure (Table 2).
  </p>

  <figure>
    <table>
      <thead>
        <tr><th>Policy</th><th>Empty cosmos</th><th>Aligned ASIs only</th><th>∃ 1 predator ASI</th></tr>
      </thead>
      <tbody>
        <tr><td>Broadcast (METI / Dyson)</td><td>Zero upside</td><td>Modest upside (contact)</td><td><em>Irreversible extinction risk</em></td></tr>
        <tr class="hl"><td>Remain dark &amp; listen</td><td>Zero downside</td><td>Reversible (disclose later)</td><td>Survival preserved</td></tr>
      </tbody>
    </table>
    <figcaption>
      Table 2. Asymmetric decision matrix under observational degeneracy. Non-disclosure weakly dominates
      across all states of the world.
    </figcaption>
  </figure>

  <p>
    A silent night sky need not signify solitude, nor must it signify universal malice. Paradoxically, the very
    ethical and epistemic principles required to construct safe, aligned superintelligence—corrigibility,
    person-affecting care, and reversibility—independently generate a quiet cosmos. Luminosity is a brief
    symptom of technological infancy; stars burn on like primitive campfires while mature minds endure cold,
    reversible, and unseen. Until humanity attains distributed, unkillable resilience, decision theory
    prescribes a single invariant maxim: listen closely, cultivate resilience in quietude, and refrain from
    irreversible disclosure.
  </p>

  <h2>References</h2>
  <ul class="refs">
    <li>Benford, James. 2019. “Looking for Lurkers: Co-Orbiters as SETI Observables.” <cite><em>Astrobiology</em></cite> 19 (11): 1379–85.</li>
    <li>Blandford, R. D., and R. L. Znajek. 1977. “Electromagnetic Extraction of Energy from Kerr Black Holes.” <cite><em>Monthly Notices of the Royal Astronomical Society</em></cite> 179 (3): 433–56.</li>
    <li>Bostrom, Nick. 2014. <cite><em>Superintelligence: Paths, Dangers, Strategies</em></cite>. Oxford University Press.</li>
    <li>Brin, Glen David. 1983. “The Great Silence: The Controversy Concerning Extraterrestrial Intelligent Life.” <cite><em>Quarterly Journal of the Royal Astronomical Society</em></cite> 24: 283–309.</li>
    <li>Hanson, Robin, Daniel Martin, Calvin McCarter, and Jonathan Paulson. 2021. “If Loud Aliens Explain Human Earliness.” <cite><em>The Astrophysical Journal</em></cite> 922 (2): 182.</li>
    <li>Landauer, Rolf. 1961. “Irreversibility and Heat Generation in the Computing Process.” <cite><em>IBM Journal of Research and Development</em></cite> 5 (3): 183–91.</li>
    <li>Liu, Cixin. 2008. <cite><em>The Dark Forest</em></cite>. Chongqing Press.</li>
    <li>Parfit, Derek. 1984. <cite><em>Reasons and Persons</em></cite>. Oxford University Press.</li>
    <li>Penrose, Roger. 1969. “Gravitational Collapse: The Role of General Relativity.” <cite><em>Rivista Del Nuovo Cimento</em></cite> 1: 252–76.</li>
    <li>Sandberg, Anders, Stuart Armstrong, and Milan M. Ćirković. 2017. “That Is Not Dead Which Can Eternal Lie: The Aestivation Hypothesis for Resolving Fermi’s Paradox.” <cite><em>Journal of the British Interplanetary Society</em></cite> 70: 406–15.</li>
    <li>Turner, Alexander Matt, Dylan Hadfield-Menell, and Prasad Tadepalli. 2020. “Conservative Agency via Attainable Utility Preservation.” In <cite><em>Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society</em></cite>, 385–91.</li>
    <li>Wright, Jason T., Roger L. Griffith, Steinn Sigurdsson, Matthew S. Povich, and Brendan Mullan. 2015. “The Ĝ Infrared Search for Extraterrestrial Civilizations with Large Energy Supplies. III. The Reddest Extended Sources in WISE.” <cite><em>The Astrophysical Journal Supplement Series</em></cite> 219 (2): 19.</li>
  </ul>

  <nav><a href="/">Andrew Gazelka</a><a href="/papers/{paper.slug}.pdf">PDF</a></nav>
</main>
