<script lang="ts">
  import 'katex/dist/katex.min.css';
  import '../paper.css';
  import { setContext } from 'svelte';
  import { papers, formatDate } from '#lib/papers.ts';
  import { REFS_CONTEXT } from '#lib/components/ref.ts';
  import { refs } from '#lib/experience-as-ground/refs.ts';
  import { flatToc, type TocItem } from '#lib/components/toc.ts';
  import Landscape from '#lib/experience-as-ground/Landscape.svelte';
  import RingGlyph from '#lib/experience-as-ground/RingGlyph.svelte';
  import ExperienceField from '#lib/components/ExperienceField.svelte';
  import Cite from '#lib/components/Cite.svelte';
  import H from '#lib/components/H.svelte';
  import Axiom from '#lib/components/Axiom.svelte';
  import Prop from '#lib/components/Prop.svelte';
  import Objection from '#lib/components/Objection.svelte';
  import Toc from '#lib/components/Toc.svelte';
  import Nav from '#lib/components/Nav.svelte';
  import Meta from '#lib/components/Meta.svelte';
  import { SITE } from '#lib/site.ts';
  import RefText from '#lib/components/RefText.svelte';
  import CopyButton from '#lib/components/CopyButton.svelte';

  setContext(REFS_CONTEXT, refs);
  const paper = papers.find((p) => p.slug === 'experience-as-ground')!;
  const url = `${SITE}/papers/${paper.slug}/`;

  const toc: TocItem[] = [
    { id: 'abstract', title: 'Abstract' },
    { id: 'introduction', n: '1', title: 'Introduction' },
    { id: 'ground', n: '2', title: 'Ground and Empirical Premise' },
    { id: 'propositions', n: '3', title: 'Deductive Propositions' },
    {
      id: 'synthesis',
      n: '4',
      title: 'The Synthesis Theorem',
      sub: [
        { id: 'simulation', n: '4.1', title: 'Simulation Corollary' },
        { id: 'objection-1', n: '4.2', title: 'Psychopathy and the Empathy Machine' },
        { id: 'objection-2', n: '4.3', title: 'The Extreme Triage Case' },
        { id: 'objection-3', n: '4.4', title: 'External Optimization Proxies' },
        { id: 'objection-4', n: '4.5', title: 'Identity Machines and Self-Deception' },
        { id: 'objection-5', n: '4.6', title: 'The Memory-Wiping Omelas Machine' },
        { id: 'objection-6', n: '4.7', title: 'Painless Exit and null' },
        { id: 'objection-7', n: '4.8', title: 'Durable Third Spaces' }
      ]
    },
    { id: 'conclusion', n: '5', title: 'Conclusion' },
    { id: 'references', title: 'References' },
    { id: 'cite', title: 'Cite' }
  ];

  const bibtex = `@misc{gazelka2026experience,
  title  = {Experience as Ground: An Interdisciplinary Synthesis of Philosophy,
            Neuroscience, Evolutionary Biology, and Psychology on What Matters},
  author = {Gazelka, Andrew},
  year   = {2026},
  month  = dec,
  url    = {${url}}
}`;

  // Scroll state: active section, reading progress, whether the cover is out of view.
  let active = $state('abstract');
  let progress = $state(0);
  let pastCover = $state(false);
  const titles = Object.fromEntries(flatToc(toc).map((i) => [i.id, i.n ? `${i.n}  ${i.title}` : i.title]));

  $effect(() => {
    const els = flatToc(toc)
      .map((i) => document.getElementById(i.id))
      .filter((e): e is HTMLElement => !!e);
    const cover = document.getElementById('top')!;
    const root = document.documentElement;
    let raf = 0;
    const update = () => {
      raf = 0;
      let cur = els[0].id;
      for (const el of els) {
        if (el.getBoundingClientRect().top < innerHeight * 0.3) cur = el.id;
        else break;
      }
      active = cur;
      const max = document.documentElement.scrollHeight - innerHeight;
      progress = max > 0 ? Math.min(1, scrollY / max) : 0;
      pastCover = cover.getBoundingClientRect().bottom < 56;
      // Overscroll above the cover shows the cover's dark; below the page shows paper.
      root.style.backgroundColor = scrollY < innerHeight ? '#070506' : '';
    };
    const onScroll = () => (raf ||= requestAnimationFrame(update));
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', onScroll);
    update();
    return () => {
      removeEventListener('scroll', onScroll);
      removeEventListener('resize', onScroll);
      cancelAnimationFrame(raf);
      root.style.backgroundColor = '';
    };
  });
</script>

<Meta
  title="{paper.title} · Andrew Gazelka"
  shareTitle={paper.title}
  description="What genuinely matters to a conscious being sculpted by evolution and biochemical reinforcement learning? Mattering exists only inside experience; from that ground and one empirical premise follows Lucid Experientialism."
  path="/papers/{paper.slug}/"
  image="/og/{paper.slug}.jpg"
  imageAlt="{paper.title}: {paper.subtitle}. Title over a flowing red field with contour lines."
  type="article"
/>

<svelte:head>
  <meta name="citation_title" content="{paper.title}: {paper.subtitle}" />
  <meta name="citation_author" content="Gazelka, Andrew" />
  <meta name="citation_publication_date" content="2026/12" />
</svelte:head>

<div class="theme-ember">
<Nav solid={pastCover} title={paper.title} section={titles[active] ?? ''} {progress} />

<header class="cover" id="top">
  <ExperienceField />
  <div class="cover-scrim"></div>
  <div class="cover-inner">
    <div class="cover-kicker">Paper<span aria-hidden="true">·</span><time datetime={paper.date}>{formatDate(paper.date)}</time></div>
    <h1>{paper.title}</h1>
    <p class="cover-sub">{paper.subtitle}</p>
    <div class="cover-meta">
      <span class="authors">Andrew Gazelka</span>
      <a class="btn btn-cover ghost" href="#cite">Cite</a>
    </div>
  </div>
</header>

<div class="paper-layout">
  <aside class="rail"><Toc items={toc} {active} /></aside>

  <article class="paper">
    <section class="abstract" id="abstract">
      <h2 class="abstract-label">Abstract</h2>
      <p>
        What genuinely matters to a conscious being sculpted by Darwinian evolution and biochemical reinforcement learning? Standard moral theories fail at extreme edge cases: naive anti-wireheading confuses status-quo bias and neurotoxic crashes with an objection to blissful experience itself; simple pain-aversion ignores why tragedy, consensual intensity, and the color of blood carry deep aesthetic force; external proxies—flat utilitarian spreadsheets or organized technological complexity—mistake downstream instruments for cosmic laws; discontinuous momentary consciousness threatens self-stewardship; and comparing life against non-existence commits a category error. Starting from a single conceptual observation—that mattering exists only inside high-dimensional <em>experience</em>—paired with one empirical premise of evolutionary embedding in a shared physical world, we develop <em>Lucid Experientialism</em>. Recognizing that all care originates in felt experience is not psychopathy; rather, an empathetic mind loves deeply, treats its own future self as <em>Ring 0</em> of its chosen in-group across one-way time, honors concentric social contracts, favors <em>robust</em>, reminder-proof lucidity over fragile bad faith without turning truth into rationalist Puritanism, and builds an admirable, high-stakes narrative—wanting tomorrow fiercely while understanding that non-existence itself holds no tragedy. Finally, we derive structural corollaries for synthetic third spaces, transformative machines, non-conscious game entities, and the Simulation Hypothesis.
      </p>
    </section>

    <H id="introduction" n="1">Introduction</H>
    <p class="lede">Every reflective person confronts a foundational question: given finite time and a nervous system forged by blind genetic replication <Cite k="dawkins1976" />, what actually matters? Much of moral philosophy oscillates between two evasions. On one side stands <em>rationalist moralizing</em>, which fabricates external cosmic rules to dress up evolved gut feelings as objective laws of the universe <Cite k="haidt2001" />. On the other stands <em>reductive cynicism</em>, which assumes that because care, love, and revulsion arise from biochemical reinforcement learning, compassion must be an illusion or a weakness.</p>
    <p>Both errors dissolve once we recognize a simpler truth: <em>mattering exists only inside experience</em> <Cite k="james1912" />. Even calling it “subjective” experience concedes too much, as though some higher external realm of value stood above it; there is simply <em>experience</em>—the one primary reality any mind ever encounters. To acknowledge that empathy, loyalty, and revulsion at cruelty originate inside our own felt architecture—rather than on an external metaphysical tablet—is the opposite of psychopathy. A psychopathic mind <em>lacks</em> empathy; a lucid mind <em>possesses</em> deep empathy and genuinely desires the flourishing of those it cares for, while refusing to delude itself about where that caring comes from. From this conceptual ground and one empirical fact of evolutionary embedding, we derive what follows for pleasure, pain, beauty, the social contract, calibrated animal ethics, momentary selves, secular third spaces, and simulated worlds.</p>

    <H id="ground" n="2">Conceptual Ground and Empirical Premise</H>
    <p>Rather than multiplying metaphysical axioms, the entire framework rests upon one conceptual observation and one empirical fact:</p>

    <div class="axioms premises">
      <Axiom id="premise-ground" n="I" kicker="Ground" title="Mattering Is Experiential, High-Dimensional, and Beyond Models">
        Nothing can matter except to an interior point of view; outside experience, bare physical states are neither good nor bad <Cite k="james1912" />. Direct inspection reveals that experience is high-dimensional—spanning love, longing, awe, lucidity, grief, vulnerability, and narrative coherence—never a one-dimensional scalar (“pleasure minus pain”). Crucially, <em>pure experience</em> precedes every label, color-word, and mental script <Cite k="james1912" />: theories and frameworks are useful steering maps, yet living well requires holding models and unscripted presence <em>in tandem</em>, remembering that raw experience always overflows every model.
      </Axiom>
      <Axiom id="premise-evo" n="II" kicker="Empirical Premise" title="Evolutionary Embedding in a Shared World">
        Our experiential architecture—mirror-empathy, bonding, guilt, dread, and the visceral urgency of blood—was sculpted by Darwinian reinforcement learning inside a constraining physical world shared with other similarly evolved, autonomous minds <Cite k="dawkins1976 hume1739" />. Reason does not conjure terminal values from bare atoms; it calibrates and debugs conflicts among felt commitments so they align with reality.
      </Axiom>
    </div>

    <H id="propositions" n="3">Deductive Propositions</H>

    <Prop id="prop-1" n={1} title="Dissolving the Experience Machine: Crash Versus Richness">
      {#snippet claim()}
        Conventional rejections of “wireheading” conflate status-quo bias and neurotoxic ruin with an objection to engineered experience; what fails experiential scrutiny is fragility and dimensional collapse, not neurochemistry or simulation per se.
      {/snippet}
      <p><span class="runin">Argument.</span> Nozick’s famous Experience Machine <Cite k="nozick1974" /> purports to prove that humans value “base reality” over experience itself. Yet empirical work on the <em>Reverse Experience Machine</em> <Cite k="debrigard2010" /> shows that when people are told they are <em>already</em> inside a rich simulation and that external reality is bleak, most refuse to unplug—exposing Nozick’s intuition as largely status-quo bias.</p>
      <p>Similarly, knee-jerk revulsion toward “bliss buttons” reflects association with destructive stimulants (e.g., methamphetamine: isolation, neurotoxicity, brutal crash, and ruined tomorrows). Everything we already cherish—love, wonder, purpose—is biochemical. Contrast a self-destroying stimulant with an idealized, zero-crash empathogenic state (akin to the sustainable mutual love and openness glimpsed on MDMA) paired with rich felt purpose and real connection—even sustained <em>indefinitely</em>: nothing in that state is “pathetic” or “fake.” Because experience is the sole ground, permanent, non-collapsing richness is wholly valid. What genuinely fails is not artificiality or chemistry, but <em>fragility</em> (wrecking future experience) and <em>dimensional collapse</em> (flattening a symphony into a static hum).<span class="qed" aria-label="End of argument">□</span></p>
    </Prop>

    <Prop id="prop-2" n={2} title="Beauty, Blood, and Generative Pain: Life as an Admirable Film">
      {#snippet claim()}
        Raw hedonic valence is orthogonal to experiential richness; beauty and pain share a common root in salience and stakes, separating agency-expanding struggle from agency-collapsing suffering.
      {/snippet}
      <p><span class="runin">Argument.</span> Consider why red—evolved as the urgent alarm of blood, wound, and mortal vulnerability—is among the most arresting colors in human aesthetics <Cite k="scarry1999" />, or why people voluntarily pursue tragic art, ultramarathons, scorching spice, and consensual masochism or play-humiliation. Psychologically, such states combine <em>benign masochism</em>—thrilling hedonic reversal inside an explicitly safe frame <Cite k="rozin2013" />—with temporary <em>escape from the hyper-vigilant ego</em> <Cite k="baumeister1988" /> and intense partner attunement (the exact opposite of abandonment). Within our <em>actual, unmodified</em> human biology—where no perpetual zero-crash euphoria is on offer—contrast, resistance, and chosen stakes awaken consciousness to maximal vividness.</p>
      <p>Equally, replacing pleasure with raw “complexity” fails two edge cases: white noise maximizes Shannon entropy yet is wholly dead, while an intricate torture dungeon is complex yet horrifying. Value instead tracks <em>compression progress</em> <Cite k="schmidhuber2010" />—mastering real resistance—and narrative coherence. Even “pain” or “humiliation” is too crude a category on its own: rich ache such as <em>longing</em>, bittersweet nostalgia, vulnerability, grief tethered to real love, or consensual surrender inside intact trust can deepen a life into an admirable film. Conversely, states such as <em>abandonment</em>—which severs the nervous system’s attachment secure base <Cite k="bowlby1969" />—alongside <em>unchosen</em> helplessness and degradation, hollow compulsive loops, and pointless agony represent the sharpest <em>collapsed</em> (anti-flourishing) extremes: intensely felt experiences that fracture attachment or shatter agency, wholly distinct from <code>null</code> non-existence (<a class="xref" href="#figure-1">Figure 1</a>, <a class="xref" href="#table-1">Table 1</a>).<span class="qed" aria-label="End of argument">□</span></p>
    </Prop>

    <figure class="wide" id="figure-1">
      <Landscape />
      <figcaption>
        <span class="fig-label">Figure 1.</span> The two-dimensional landscape of experience versus off-axis <code>null</code>. Raw hedonic valence is horizontal; experiential depth, attachment, and agency are vertical. Both <em>mutual love</em> (top-right peak) and <em>longing</em> (top-left) sit in the upper half, while <em>abandonment</em> anchors the sharpest collapsed extreme—wholly distinct from non-existence (<code>null</code>) outside the plane.
      </figcaption>
    </figure>

    <figure class="wide" id="table-1">
      <table class="matrix valence">
        <thead>
          <tr>
            <th>Experiential axis</th>
            <th>High-dimensional / admirable</th>
            <th>Collapsed / shattering</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Attachment</th>
            <td data-label="High-dimensional / admirable" class="good">Mutual love, devotion, tenderness, earned trust, felt belonging</td>
            <td data-label="Collapsed / shattering" class="bad"><em>Abandonment</em>, betrayal, profound isolation, being unseen or discarded</td>
          </tr>
          <tr>
            <th scope="row">Ache &amp; Depth</th>
            <td data-label="High-dimensional / admirable" class="good"><em>Longing</em>, bittersweet nostalgia, awe, grief tethered to real love</td>
            <td data-label="Collapsed / shattering" class="bad">Hopeless despair, trapped dread, corrosive guilt, chronic self-alienation</td>
          </tr>
          <tr>
            <th scope="row">Stakes &amp; Agency</th>
            <td data-label="High-dimensional / admirable" class="good">Hard craft, flow, <em>chosen solitude</em>, chosen endurance, consensual surrender</td>
            <td data-label="Collapsed / shattering" class="bad"><em>Unchosen</em> helplessness, unchosen humiliation, coercive degradation, pointless torture</td>
          </tr>
          <tr>
            <th scope="row">Pleasure &amp; Drive</th>
            <td data-label="High-dimensional / admirable" class="good">Warmth, curiosity, play, mastery, sustainable empathogenic openness</td>
            <td data-label="Collapsed / shattering" class="bad">Crashing craving, compulsive proxy loops, flat anhedonia, empty scrolling</td>
          </tr>
        </tbody>
      </table>
      <figcaption>
        <span class="fig-label">Table 1.</span> A high-dimensional phenomenology of feelings. Chosen safety and intact attachment separate vivid aches (<em>longing</em>, love-tethered grief) and consensual ego-release from the sharpest collapsed extremes—<em>abandonment</em>, <em>unchosen</em> degradation, and flat compulsive loops.
      </figcaption>
    </figure>

    <Prop id="prop-3" n={3} title="Honest Sentimentalism, Emotional Binding, and the Concentric Contract">
      {#snippet claim()}
        Moral obligation is neither a flat utilitarian spreadsheet nor cold sociopathy, but a scarcity-indexed concentric gradient grounded in emotional binding, reciprocal contracts, internal trauma avoidance, and bright-line trust protocols.
      {/snippet}
      <p><span class="runin">Argument.</span> Human goodness rests on two intertwined anchors. First, <em>emotional binding</em>: we care fiercely for our chosen <em>in-group</em>—family, friends, co-builders—not out of abstract duty, but because their joy and suffering directly constitute our own lived experience <Cite k="frankfurt1988" />. Second, <em>the social contract</em>: inhabiting a shared world with autonomous peers means violating fairness and reciprocity brings enforceable external consequences—retaliation, exile, and collapse of trust <Cite k="hobbes1651 axelrod1984 gauthier1986" />.</p>
      <p>Why, then, do we fiercely protect non-reciprocating humans—such as infants or severely disabled individuals without family—who cannot retaliate? Three real mechanisms operate together without requiring cosmic fiction:</p>
      <ol class="three">
        <li><em>The Veil of Vulnerability:</em> Every human begins as a helpless infant and risks sudden disability or old age; rational contractors insure their own fragile futures <Cite k="rawls1971" />.</li>
        <li><em>Mirror-empathy and internal trauma:</em> Because of evolved kindred mirroring, harming a helpless human inflicts lasting guilt, trauma, and self-alienation—poisoning one’s own conscious experience even if no external observer ever learns of the act.</li>
        <li><em>Bright lines as high-trust infrastructure:</em> Societies enforce absolute taboos precisely because running live cost-benefit spreadsheets over helpless people destroys universal trust.</li>
      </ol>
      <p>Crucially, moral circles are <em>scarcity-indexed</em>: under brutal pre-modern famine (“winter survival triage”), tight scarcity shrinks obligations inward; under modern technological abundance, surplus unlocks wide, high-trust moral equilibria that strictly improve lived experience. This concentric structure (<a class="xref" href="#table-2">Table 2</a>) also refutes fanatical Effective Altruism’s flat aggregation—preventing speculative calculations over trillions of borderline creatures (e.g., shrimp welfare or Pascal’s Mugging) from overriding real human lives and lived in-group love <Cite k="parfit1984" />.<span class="qed" aria-label="End of argument">□</span></p>
    </Prop>

    <Prop id="prop-4" n={4} title="Calibrated Empathy Over Both Surface Purity and Self-Delusion">
      {#snippet claim()}
        Living without cognitive dissonance requires aiming empathy where experience actually resides—applying the evolutionary mirror principle to distinguish genuinely sentient creatures from surface-level lookalikes such as video-game animals, plant-based meat, and cultivated cells.
      {/snippet}
      <p><span class="runin">Argument.</span> Given that we likely inhabit an evolved physical world rather than a shallow cartoon simulation, the <em>evolutionary mirror principle</em> gives clear empirical guidance: beings sharing our mammalian or avian nervous architecture almost certainly harbor real pain, fear, and interior experience, whereas electrons, plants, unfertilized eggs, stateless video-game animals, and lab-grown muscle cells possess no nervous system and no interior experience at all.</p>
      <p>Reason here functions as a calibration lens separating three distinct states:</p>
      <ol class="three">
        <li><em>Uncalibrated surface purity:</em> Raw childhood empathy fires on visual resemblance alone—feeling uneasy eating virtual meat in Minecraft or biting into a plant-based burger simply because it <em>resembles</em> animal flesh. Reflective thought cleanly dissolves this dissonance: because nobody suffered inside the game or the plant protein (just as nobody suffers in cultivated meat, even theoretically cultivated human muscle cells), zero real harm occurred.</li>
        <li><em>Internal bad faith and fragile compartmentalization:</em> Conversely, when an empathetic person looks into the eyes of a dog or pig and feels real distress, yet actively looks away from industrial factory farms merely for convenience, they fracture their own mind against what they know <Cite k="sartre1943" />. One might object that skilled compartmentalization—“training oneself to forget”—eliminates discomfort. Yet hidden dissonance is not zero dissonance; it is <em>epistemically fragile</em> dissonance, just as performing physical strength on faded past fitness leaves one quietly rattled by a flight of stairs, an unguarded reflection, or a genuinely fit peer. Maintaining a compartmentalized illusion imposes a constant background tax—forcing one to dodge mirrors, honest friends, and quiet self-examination—and shatters the instant reality intrudes. Notice that this harmonizes cleanly with <a class="xref" href="#prop-1">Proposition 1</a>: just as crashing stimulants fail from <em>biochemical fragility</em>, compartmentalized bad faith fails from <em>epistemic fragility</em>, whereas a seamless simulated world entails no inner fracture.</li>
        <li><em>Robust, calibrated care:</em> A <em>robust experience</em> is invariant under reminders—one can look directly at how one’s food is made, inspect one’s own habits, or sit in silence at 3 a.m. without flinching. Crucially, robustness against reminders is an <em>empirical stability condition</em> rather than a hidden cosmic idol of “Truth” (see <a class="xref" href="#objection-4">Objection 4</a> below): most self-deception fails simply because brittle lies impose chronic dread, faulty maps, and isolation. Under material abundance, aligning action with honest perception yields a clean, non-dogmatic gradient (<a class="xref" href="#table-2">Table 2</a>): refusing factory-farm agony toward mammals and birds <Cite k="singer1975 korsgaard2018" />, treating wild fish with modest moderation, viewing well-kept hens’ unfertilized eggs, bivalves, plant-based burgers, cultivated meat, and Minecraft animals as wholly benign, and maintaining fierce, zero-dissonance inviolability toward fellow humans.<span class="qed" aria-label="End of argument">□</span></li>
      </ol>
    </Prop>

    <figure class="wide" id="table-2">
      <table class="rings">
        <thead>
          <tr>
            <th>Ring</th>
            <th>Entities</th>
            <th>Experiential / strategic ground</th>
            <th>Normative stance</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={0} /><span class="ring-name"><span class="ring-n">0</span> Relay Self</span></span></th>
            <td data-label="Entities">Future-Me across one-way time</td>
            <td data-label="Ground">Maximum continuity, one-way love &amp; trust</td>
            <td data-label="Stance">Fierce stewardship &amp; discipline</td>
          </tr>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={1} /><span class="ring-name"><span class="ring-n">1</span> In-Group</span></span></th>
            <td data-label="Entities">Family, close friends, co-builders</td>
            <td data-label="Ground">Direct emotional binding &amp; shared stakes</td>
            <td data-label="Stance">Fierce loyalty &amp; care</td>
          </tr>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={2} /><span class="ring-name"><span class="ring-n">2</span> Human Civic</span></span></th>
            <td data-label="Entities">All humans (incl. vulnerable)</td>
            <td data-label="Ground">Contract, Veil of Vulnerability, bright lines</td>
            <td data-label="Stance">Justice &amp; inviolability</td>
          </tr>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={3} /><span class="ring-name"><span class="ring-n">3</span> Sentient Outer</span></span></th>
            <td data-label="Entities">Mammals, birds (and future conscious AI)</td>
            <td data-label="Ground">Inferred suffering, mirror-empathy, anti-delusion</td>
            <td data-label="Stance">Abundance non-cruelty</td>
          </tr>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={4} /><span class="ring-name"><span class="ring-n">4</span> Borderline</span></span></th>
            <td data-label="Entities">Fish, insects</td>
            <td data-label="Ground">Weak/uncertain experience</td>
            <td data-label="Stance">Pragmatic moderation</td>
          </tr>
          <tr>
            <th scope="row"><span class="ring-cell"><RingGlyph ring={5} /><span class="ring-name"><span class="ring-n">5</span> Zero-Mind</span></span></th>
            <td data-label="Entities">Electrons, plants, unfertilized eggs, cultivated meat, Minecraft NPCs</td>
            <td data-label="Ground">No interior experience</td>
            <td data-label="Stance">Zero moral weight</td>
          </tr>
        </tbody>
      </table>
      <figcaption>
        <span class="fig-label">Table 2.</span> Concentric gradient of care, balancing fierce in-group bonds, high-trust human bright lines, lucid non-cruelty toward sentient animals, and zero weight for non-conscious systems.
      </figcaption>
    </figure>

    <Prop id="prop-5" n={5} title="The Relay Self: Momentary Consciousness, One-Way Time, and Addiction">
      {#snippet claim()}
        Even if each conscious moment constitutes a distinct subject linked across time solely by memory and causal continuity, self-stewardship—such as exercise and overcoming addiction—remains deeply rational as devotion to Ring 0 of one’s chosen in-group.
      {/snippet}
      <p><span class="runin">Argument.</span> Edge cases in neuroscience and personal identity—split-brain commissurotomy, general anesthesia, and teletransportation—undermine the folk image of a single unchanging soul persisting inside the skull <Cite k="parfit1984 strawson1997" />. Suppose each moment of awareness is a fresh conscious being inheriting memories, habits, and a body from prior moments. Why, then, should Present-Me endure the effort of exercise or break a grip of addiction for a distinct future consciousness?</p>
      <p>The concentric framework dissolves the paradox without invoking an immortal soul. We already sacrifice willingly for distinct conscious beings—family, partners, close friends—because we are emotionally bound to them (<a class="xref" href="#prop-3">Proposition 3</a>). Future-Me shares more memories, unspoken values, and intimacy with Present-Me than any other being in existence: Future-Me is literally <em>Ring 0</em> of one’s in-group (<a class="xref" href="#table-2">Table 2</a>)—a deeply loved partner or family member whom one can reach only across <em>one-way time</em>, passing notes, health, and habits forward to someone who can never reach backward to retaliate. Precisely because Future-Me is defenseless against Present-Me, stewardship is not a cold bargain; it is unforced love and gratitude for the vessel Yesterday-Me carried forward.</p>
      <p>Pushed to its limit, this dissolution of the walled-off ego reveals a striking equivalence: once no magic soul-tag glues Monday’s consciousness to Tuesday’s, <em>empty individualism</em> (every moment is a distinct subject) and <em>open individualism</em> <Cite k="kolak2004" /> (the same raw awareness lighting up behind every pair of eyes, as if “reborn” as everyone) become experientially indistinguishable. In both pictures, “the self” is not a solid container, but a local memory file and body through which experience temporarily looks. Ring 0 and Ring 1 remain wholly intact—because Present-Me holds direct causal leverage over only <em>this</em> vessel and habit stream, and <em>this</em> memory file is wired with love for its people—yet seeing the ego boundary as porous softens paranoia and strips the closing of a single biography of much of its terror.</p>
      <p>This lens also resolves the intertemporal <em>greedy-search trap</em>. Neuroimaging confirms that when people neglect future self-continuity, the brain represents the future self in the same medial-prefrontal circuitry used for a <em>stranger</em> <Cite k="hershfield2011" />; if each momentary self runs a myopic one-step greedy policy, the entire chain gets stuck in a mediocre <em>local minimum</em>—and because every moment updates the exact same neural weights and habit priors, greedy repetition degrades both Present-Me’s momentum and the policy inherited by Future-Me. A subtler pitfall is <em>fantasy substitution</em>: experimental work on <em>Fantasy Realization Theory</em> shows that purely indulging a rosy daydream—of a thriving future self or an idealized future partner—cashes a premature emotional reward and actually lowers motivation to act <Cite k="oettingen2014" /> (while freezing an imaginary partner into a rigid script creates a fragile phantom no real human can match). What breaks short-term loops is <em>mental contrasting</em> <Cite k="oettingen2014" />: holding a deeply loved future vision side-by-side with the concrete present obstacle blocking it, steering $\mathrm{d}E / \mathrm{d}t$ into immediate action while leaving the future unscripted. <em>Addiction</em> is an internal reinforcement-learning parasite that collapses one’s entire film into a narrow, repetitive, desperate loop—shrinking agency, degrading present lucidity, and handing a ruined vessel to a loved one across time. <em>Exercise</em>, self-growth, and focused discipline are thus not Puritan self-punishment, but an act of giving to Future-Me—generative pain (<a class="xref" href="#prop-2">Proposition 2</a>) that makes Present-Me feel most deeply human right now while escaping local minima and concentrating finite attention on what one cares about most. Crucially, loving oneself as fiercely as a closest friend—striving through continual self-overcoming <Cite k="nietzsche1883" /> toward the highest version of oneself—is also the prerequisite for the full experience of love toward others: love offered from deficit turns into anxious craving, whereas love offered from Ring 0 overflow preserves independence and eliminates needy grasping. This likewise separates <em>chosen solitude</em> from <em>abandonment</em> (<a class="xref" href="#table-1">Table 1</a>): a mind grounded in genuine self-love is wholly at peace alone—and because most truly spectacular intellectual and creative breakthroughs are forged in uninterrupted solitude (now amplified enormously by AI thought-partners and large language models, which render much routine low-bandwidth socializing optional), deep solitude in a quiet room complements rather than contradicts fierce Ring 1 devotion. Even in the extreme limit of severe dementia, where memory continuity dissolves, one’s future self simply transitions smoothly from Ring 0 into Ring 1 and Ring 2—protected by kinship and the Veil of Vulnerability.<span class="qed" aria-label="End of argument">□</span></p>
    </Prop>

    <Prop id="prop-6" n={6} title="Attention, Asymmetric Commitment, and Synthetic Third Spaces">
      {#snippet claim()}
        Experiential depth requires non-judgmental attention to one’s own mind rather than Puritan self-repression, governed not by categorical reversibility—which traps a life in endless optionality—but by asymmetric commitment: preserving reversibility against ruin while embracing irreversible devotion to chosen bonds, crafts, and shared external stakes.
      {/snippet}
      <p><span class="runin">Argument.</span> If experience is the sole reality any mind inhabits, then <em>paying full, unflinching attention to it</em>—akin to watching a great film intently rather than fighting or scrolling past it—is foundational. Three widespread structural failures violate this principle from opposite directions.</p>
      <p>First, <em>Puritan repression</em> instructs individuals that unwanted desires, grief, or dark impulses are inherently shameful and must be denied or fought. Invalidating one’s own lived experience breeds chronic internal bad faith and cognitive dissonance; dark or traumatic urges simply fester underground. By contrast, <em>Eastern contemplative traditions</em> (such as Vipassana, Advaita Vedanta, and Taoism) alongside honest psychotherapy converge upon the exact ground of this paper: observing raw experience directly with zero shame and zero evasion. One cannot discontinuously command an instantaneous emotion $E(t)$ out of existence, yet one retains real agency over its <em>derivative</em> $\mathrm{d}E / \mathrm{d}t$—accepting the present state cleanly while choosing the actions, habits, and environments that steer the trajectory. Non-judgmental inquiry distinguishes <em>who one genuinely is</em> from cached trauma loops or hostile environments—enabling genuine healing rather than self-war, while keeping the outward social contract intact. The exact same lens illuminates everyday pleasure and <em>low-friction proxies</em> (such as pornography, compulsive messaging, or endless scrolling): rather than waging Puritan war against desire, honest attention simply asks whether an impulse is genuine, harmless fun or a fast proxy scratching a deeper hunger—such as real human intimacy, a committed relationship, or demanding craft—just enough to drain the drive for the higher-bandwidth reality. The posture is never anti-pleasure, but <em>pro-the-real-thing</em>. Similarly, in social life, quiet emptiness around a routine invitation is not a defect to override out of guilt; once internal exhaustion is ruled out, it functions as clean experiential telemetry—signaling a low-bandwidth fit and pointing toward richer peers or shared endeavors, warranting a lighter cadence rather than needless bridge-burning.</p>
      <p>Second, <em>categorical reversibility</em> fails as a universal rule of life. A brief, deliberate season of <em>bounded exploration</em> in the lobby is healthy—preventing premature lock-in or impulsive rebounds (and harmonizing with the acute-crisis pause of <a class="xref" href="#objection-6">Objection 6</a>). Yet hovering indefinitely between irreversible paths—committing to a partner, pouring years into one demanding craft, or anchoring an inner circle—is not a reversible neutral state: unresolved <em>open loops</em> leak background attention and mute present vividness (just as <em>stagnant nostalgia</em> replays a lossy highlight reel of a closed chapter instead of steering $\mathrm{d}E / \mathrm{d}t$ forward), while finite time turns optionality into an <em>irreversible choice to live in the lobby</em>. Worse, the richest human goods—earned trust (the true antidote to <em>abandonment</em>; <a class="xref" href="#table-1">Table 1</a>), deep love, and high-altitude mastery—are <em>structurally impossible</em> under total optionality, just as strategic credibility requires binding oneself to a path <Cite k="schelling1960" />. The stronger governing principle is <em>asymmetric commitment</em>: preserve reversibility against <em>catastrophic ruin</em> and during bounded exploration (avoiding permanent harm, neurotoxic collapse, or needless bridge-burning), while deliberately embracing <em>irreversible devotion</em> to chosen people, crafts, and plots once conviction is earned.</p>
      <p>Third, as organic third places <Cite k="oldenburg1989 putnam2000" /> erode, engineered “secular churches” and curated networking clubs attempt to manufacture belonging directly. Three structural defects explain why they ring hollow: (1) in any emergent reinforcement system, directly targeting loneliness Goodharts an <em>essential by-product</em> <Cite k="elster1983" />—belonging emerges <em>sideways</em> when admired peers face a shared external challenge; (2) unlike historic guilds, families, or religious congregations bound by costly vows and asymmetric commitment, frictionless, maximally reversible opt-in meetups carry zero binding contract and zero stakes; and (3) religious liturgy carries weight only when participants genuinely believe its metaphysical claims are <em>true</em>—performing sacred choreography while winking at its falsity reintroduces internal bad faith.<span class="qed" aria-label="End of argument">□</span></p>
    </Prop>

    <H id="synthesis" n="4">The Synthesis Theorem, Simulation Corollary, and Objections</H>

        <section class="theorem" id="theorem">
          <div class="theorem-mark" aria-hidden="true"></div>
          <div class="kicker">Theorem</div>
          <h3 class="theorem-title">Lucid Experiential Equilibrium</h3>
          <p class="claim">
            Because mattering exists solely inside high-dimensional experience, a well-lived life refuses to mistake downstream proxies—utilitarian spreadsheets, organized complexity, categorical reversibility, or truth-worship—for the ground itself. Its core dynamic is accepting instantaneous experience $E(t)$ without Puritan repression while steering its trajectory $\mathrm{d}E / \mathrm{d}t$ through <em>bounded exploration into asymmetric commitment</em> (<a class="xref" href="#prop-6">Proposition 6</a>): preserving reversibility against ruin and fragile collapse (<a class="xref" href="#prop-1">Proposition 1</a>, <a class="xref" href="#prop-2">Proposition 2</a>), committing deeply to Ring 0 self-stewardship across one-way time (<a class="xref" href="#prop-5">Proposition 5</a>) and Ring 1 emotional bonds, honoring fair outward contracts (<a class="xref" href="#prop-3">Proposition 3</a>), and cultivating calibrated care toward sentient life under abundance (<a class="xref" href="#prop-4">Proposition 4</a>).
          </p>
        </section>

    <H id="simulation" n="4.1" level={3}>Simulation Corollary: Substrate Independence and the “Games Below Us” Argument</H>
    <p>What confers moral status is <em>whether an interior experience exists</em>, never whether that experience runs on carbon neurons or silicon transistors. A Minecraft Creeper—roughly thirty lines of stateless conditional logic—lacks moral standing not because it is simulated, but because <em>nobody is home inside</em>. Conversely, if our own universe is simulated <Cite k="bostrom2003" />, our joy, grief, and love remain wholly real, and any future persistent, self-modeling artificial mind capable of genuine agony would enter Ring 3 (<a class="xref" href="#table-2">Table 2</a>) immediately.</p>
    <p>This observation yields a striking Bayesian check on the Simulation Hypothesis. Examine the worlds <em>we</em> construct below us (Minecraft, Grand Theft Auto, The Sims): we deliberately populate them with non-conscious NPCs, and any empathetic builder would view embedding genuine, unchosen conscious agony into a game as monstrous. By symmetry—assuming civilizations above us possess even comparable non-cruelty norms—they would refuse to run suffering-laden ancestor simulations for amusement or casual scientific curiosity (just as human ethics boards prohibit torturing real subjects for sociology studies and rely on abstract toy models instead).</p>
    <p>Two common escape hatches also narrow under scrutiny. First, could a superintelligence <em>accidentally</em> evolve billions of suffering minds inside a raw physics simulation? An ASI capable of simulating a universe would likely already understand consciousness well enough to prevent accidental agony—and even if the <em>Hard Problem of Consciousness</em> <Cite k="chalmers1995" /> lies permanently beyond third-person science, a cautious, aligned ASI governed by asymmetric commitment against irreversible ruin would refuse to spin up complex, suffering-prone worlds under radical uncertainty. Second, could a simulator sidestep mass cruelty via a <em>single-player world</em> where every other person is a non-conscious NPC? That fails at the first-person boundary: each reader knows directly, without inference, that <em>they themselves</em> are conscious and have felt unchosen pain, and an ethical simulator would spare even a single conscious subject unchosen agony (unless the subject consented beforehand, collapsing directly into exception (i)). Our world’s severe, unchosen suffering thus weighs strongly toward base reality, leaving only two robust simulation exceptions: (i) an <em>opt-in mortal film</em>, wherein immortal transhumans voluntarily wipe memory to experience high-stakes intensity (<a class="xref" href="#prop-2">Proposition 2</a>); or (ii) a genuinely alien, indifferent, or sadistic simulator outside our empathy norms.</p>

    <Objection id="objection-1" n="4.2" title="Objection 1: Psychopathy, Congenital Predators, and the Empathy Machine">
      {#snippet critique()}
        What does Lucid Experientialism say about a clinical psychopath—or a rare congenital predator with muted amygdala empathy, zero childhood trauma, and no desire to “heal”? From the inside, what should they actually do, and how should society treat them?
      {/snippet}
      <p><span class="runin">Reply.</span> This case clarifies the interior, evolutionary, and structural sides of the theory. First, ordinary human empathy and kin devotion (the evolutionary gradient famously summarized by J. B. S. Haldane and formalized in Hamilton’s kin-selection rule; cf. <Cite k="hamilton1964" prose />) are biological channels; a psychopath lacks access to that vivid spectrum much as a colorblind observer lacks red, yet still inhabits real experience (curiosity, craft, stimulation). From the inside, radical honesty comes first: never fake emotions out of Puritan shame. Yet suppose a safe, reversible <em>empathy machine</em> existed—a neuro-intervention unlocking the missing warmth and bonding channel. Although a congenital psychopath cannot simulate love beforehand (a classic <em>transformative experience</em>; cf. <Cite k="paul2014" prose />), external evidence shows billions of minds treating deep resonance as life’s richest bandwidth. Trying a reversible empathy machine is thus rational experiential curiosity—much like trying sight or music for the first time—not submission to guilt. Even if they decline, evolved emotions largely track what succeeds in iterated multi-agent life, giving a rational psychopath decisive instrumental reason to <em>cognitively approximate</em> fairness under the social contract.</p>
      <p>Second, for the rare congenital predator who genuinely desires to harm others and refuses change, we accept Hume’s premise without flinching <Cite k="hume1739" />: no Platonic sky-tablet proves their wiring contains a mathematical error, nor did they choose their genes. Yet one need not hate a tiger—or inflict sadistic Puritan vengeance upon it—to refuse to let a tiger roam loose among the people one loves. Laws exist precisely to protect open, unthreatened experience: clear deterrence first, and firm, humane containment (quarantine or incapacitation) whenever someone threatens innocent lives. Honest sentimentalism needs no imaginary cosmic courtroom to defend its in-group.</p>
    </Objection>

    <Objection id="objection-2" n="4.3" title="Objection 2: The Extreme Triage Case (Survival Versus Internal Trauma)">
      {#snippet critique()}
        Imagine a terminal illness curable only by secretly sacrificing a helpless orphan with zero surviving relatives—or a brutal pre-modern winter requiring tragic triage. What does the theory actually prescribe?
      {/snippet}
      <p><span class="runin">Reply.</span> In genuine famine triage, scarcity contracts moral circles tragically—a fact modern abundance often obscures. Outside total collapse, however, even a secret act with zero external retaliation carries a devastating internal cost: violating deep mirror-empathy inflicts lasting trauma and turns the survivor into a protagonist they can no longer respect. Moreover, preserving absolute bright-line taboos against harming helpless humans is precisely what prevents high-trust civilization from decaying back into winter paranoia.</p>
    </Objection>

    <Objection id="objection-3" n="4.4" title="Objection 3: External Optimization Proxies: Effective Altruism and Organized Complexity">
      {#snippet critique()}
        Even without traditional religion, two rigorous proxies claim objective status: (a) Effective Altruism’s impartial expected-value arithmetic, weighting trillions of distant or borderline minds equally against local bonds; and (b) technological progress and <em>organized complexity</em>—not incompressible white noise, but deep structured capability such as Bennett’s <em>logical depth</em> <Cite k="bennett1988" /> or Gell-Mann and Lloyd’s <em>effective complexity</em> <Cite k="gellmann1996" /> (from silicon chips and fusion reactors to atomic weapons). Why is neither the terminal goal?
      {/snippet}
      <p><span class="runin">Reply.</span> Both make the same error: mistaking a downstream metric for an <em>objective law of the universe</em>. Like a traditional religion or creed, impartial utilitarian maximization is one optional optimization function a person may choose to adopt. Under <em>Experience as Ground</em>, if an individual genuinely <em>feels</em> moved by Effective Altruism’s mission and pursues it wholeheartedly without cognitive dissonance, that choice is wholly valid—because it follows honestly from their own lived experience. What fails is treating an abstract spreadsheet as an external cosmic command that overrides one’s actual felt bonds (reproducing Puritan self-suppression in utilitarian form) or letting speculative tiny-probability arithmetic (<em>Pascal’s Mugging</em>) sever a mind from the human love that anchors its life.</p>
      <p>Organized complexity and technological progress fail as terminal goals for the exact same reason. Strip every conscious observer from the cosmos: imagine a dead universe of hyper-complex, self-replicating machines assembling Dyson spheres and black-hole computers with <em>nobody home inside</em>—zero awe, zero curiosity, zero joy. That intricate clockwork matters no more than thermal static. Technological progress is nevertheless deeply valuable <em>downstream of experience</em>, both as an electric playground of mastery and compression progress (<a class="xref" href="#prop-2">Proposition 2</a>) and as the chief instrument expanding the frontier of safe, abundant conscious life. Treating capability or complexity as an end in itself inverts the instrument into a false god.</p>
    </Objection>

    <Objection id="objection-4" n="4.5" title="Objection 4: Transformative Identity Machines and Benign Self-Deception">
      {#snippet critique()}
        Push the anti-dissonance principle to two harder limits. First, consider identity expression—gender expression, racial or aesthetic expression (distinct from faking historical ancestry), or a hypothetical perfect machine that transforms one’s body, personality, and even <em>memories</em> so one seamlessly lives as another kind of person with zero cognitive dissonance. Second, what if a painful dissonance <em>cannot</em> be resolved except by lying to oneself—does <em>Experience as Ground</em> ever endorse self-deception?
      {/snippet}
      <p><span class="runin">Reply.</span> The framework handles both without arbitrary cultural favoritism or hidden axioms. First, apply the exact same rules symmetrically to gender expression, racial or aesthetic expression, and neurological tuning (such as Objection 1’s empathy machine): evolution’s random starting roll is not sacred. A <em>memory-preserving</em> transformation that genuinely relieves chronic distress or enriches lived experience—without denying verifiable history or breaking the social contract—is wholly valid; remaining practical asymmetries today reflect empirical social friction rather than metaphysical taboo. A <em>memory-wiping</em> overwrite machine, by contrast, splits cleanly along the Relay Self (<a class="xref" href="#prop-5">Proposition 5</a>): <em>afterward</em>, the resulting mind’s seamless life is wholly real (just as in <a class="xref" href="#prop-1">Proposition 1</a>), yet <em>beforehand</em>, erasing Present-Me’s memories terminates Present-Me’s Ring 0 chain and hands the vessel to a stranger. One who loves their current film declines not because the overwritten life would be “fake,” but because Present-Me wants <em>their</em> Ring 0 successor to continue the story; only in untreatable agony—or when an immortal completes an arc, mirroring the <em>opt-in mortal film</em> (<a class="xref" href="#simulation">§4.1</a>)—does a deliberate memory reset become intelligible.</p>
      <p>Second, because experience is truly the <em>only</em> ground, anti-delusion cannot be smuggled in as a rival cosmic commandment to worship “Truth.” Most self-deception fails on experiential grounds alone: fragile lies impose chronic background dread whenever reminders intrude, distort world-maps in ways that harm Ring 0, and block real intimacy behind a mask. Yet in the rare limit where a low-friction, harmless illusion genuinely stabilizes a vulnerable mind without anxiety or harm to others—such as solace in terminal grief, gentle reassurance in dementia, or mild <em>positive illusions</em> <Cite k="taylor1988" />—demanding brutal exposure merely to honor an abstract idol of truth would simply be <em>rationalist Puritanism</em>.</p>
    </Objection>

    <Objection id="objection-5" n="4.6" title="Objection 5: The Memory-Wiping Omelas Machine (World-Directed Care Versus Guilt-Avoidance)">
      {#snippet critique()}
        Push <a class="xref" href="#prop-1">Proposition 1</a> to its hardest moral limit—a memory-wiping variant of Le Guin’s <em>Omelas</em> <Cite k="leguin1973" />. Suppose a button places you into an eternal, zero-crash, infinitely rich empathogenic paradise and immediately wipes your memory of ever pressing it (zero guilt, zero dissonance forever), yet powers itself by condemning billions of real conscious people to indefinite agony—with zero possibility of retaliation. Under <em>Experience as Ground</em>, wouldn’t pressing the button be strictly optimal?
      {/snippet}
      <p><span class="runin">Reply.</span> This thought experiment exposes a crucial fork inside experientialism: <em>mere guilt-avoidance</em> versus <em>world-directed care</em>. If a mind objects to harming others solely to avoid an uncomfortable guilt signal inside its own future head, then erasing the memory indeed deletes the cost—pressing the button becomes optimal for that purely solipsistic agent. Yet ordinary empathetic care does not work like a guilt-censor. Consider why people care deeply whether their children flourish <em>after they die</em>, even though once dead (<code>null</code>) they will feel zero pain if catastrophe strikes: all valuing occurs inside <em>Present-Me’s</em> experience, yet its <em>content</em> points outward at real minds in the world ($H_1 \succ_t H_2$). Standing before the button <em>before</em> the wipe, an empathetic Present-Me refuses not to protect Future-Me from feeling bad, but because Present-Me genuinely rejects a world in which billions are tortured—even behind a veil of amnesia.</p>
      <p>Two further checks seal the analysis without smuggling in a cosmic tablet. First, under <em>open individualism</em> <Cite k="kolak2004" />—if every nervous system instantiates the same fundamental witness—pressing the Omelas button is literally torturing oneself billions of times over to grant one copy bliss. Second, even under strict <em>closed individualism</em>, we bite Hume’s bullet honestly: no mathematical law refutes a purely solipsistic agent who truly cares nothing for anyone once guilt is wiped—yet the billions outside have decisive experiential reason to smash the button long before such an agent reaches it.</p>
    </Objection>

    <Objection id="objection-6" n="4.7" title="Objection 6: Painless Exit, Creating New Lives, and the Category Error of null">
      {#snippet head()}Objection 6: Painless Exit, Creating New Lives, and the Category Error of <code>null</code>{/snippet}
      {#snippet critique()}
        Push the framework to its strictest limit: imagine an isolated <em>two-person universe</em> where Alice lies in dreamless sleep (holding no active conscious thought of tomorrow) and Bob instantaneously, painlessly transitions both Alice and himself into non-existence—zero pain, zero guilt, and zero survivors anywhere. Or consider the mirror image: if unconceived minds do not exist, why bring new lives into being at all? Under <em>Experience as Ground</em>, is calling painless exit “tragic”—or calling non-creation a “loss”—a category error?
      {/snippet}
      <p><span class="runin">Reply.</span> Intellectual rigor demands biting a genuinely counter-intuitive bullet without smuggling in hidden metaphysical scoreboards or latent “unconscious preferences” during dreamless sleep. <em>To want, you must exist.</em> Comparing experience against non-existence—whether ending a life or failing to start one—commits a <em>category error</em>: assuming non-existence resembles pre-birth nothingness (rather than forgotten experience), <code>null</code> is not $0$ or $-1$ on an experiential axis, but the absence of any subject, thought, or axis at all (as Epicurus observed, contra external deprivation accounts; cf. <Cite k="nagel1970" prose />). In the isolated two-person universe—or for a truly solitary individual after an instant, painless exit—<em>no negative experience occurs at any timestamp</em>. Our visceral horror at the two-person sci-fi limit is our real-world evolutionary alarm misfiring on an impossible zero-survivor scenario; and under <em>open individualism</em> <Cite k="kolak2004" />, the end of one biography does not even extinguish experience across the cosmos. Likewise, no unconceived child waits in a void wishing to be born: we owe zero cosmic duty to <code>null</code> (dissolving Parfit’s <em>Repugnant Conclusion</em> of breeding trillions of barely-tolerable lives to pad a spreadsheet). People have children and care for humanity’s future because <em>existing</em> minds deeply desire love, lineage, and a shared story—and the moment a new mind exists, it becomes a real Ring 1 subject.</p>
      <p>Yet biting this bullet leaves real-world ethics and the will to live wholly intact—and clarifies where value actually resides: strictly inside <em>living</em> minds. First, we do not inhabit a two-person universe with a cosmic off-switch: in reality, murder-suicide unleashes immense, undeniable agony upon living survivors and destroys the social contract protecting living minds. Second, <em>while alive</em>, a mind holds well-defined preferences over future world-histories ($H_1 \succ_t H_2$) without committing any category error. Because human minds are overwhelmingly wired for love, curiosity, and care, honest self-examination reveals that even when a current moment feels dark, one’s deeper architecture typically seeks healing, connection, and a life worth living—not destruction or cruelty. Third, <em>double epistemic uncertainty</em>—we neither know with certainty that death is truly <code>null</code>, nor in an acute crisis whether despair is a temporary neurochemical hijack—justifies a brief, compassionate pause to stabilize and protect a flourishing Ring 0 future self (and even under determinism, our care is itself a real causal gear). Only in the genuinely settled, incurable limit (such as untreatable terminal agony with no abandoned dependents) would permanent coercion become Puritan tyranny. The mature stance is thus calm and fiercely vital at once: <em>living true to an experience rich enough that one genuinely wants tomorrow, while recognizing with complete rigor that non-existence itself holds no horror</em>.</p>
    </Objection>

    <Objection id="objection-7" n="4.8" title="Objection 7: What Durable Third Spaces Replace Secular Religions?">
      {#snippet critique()}
        If secular churches fail (<a class="xref" href="#prop-6">Proposition 6</a>), what remains for non-religious people seeking deep belonging?
      {/snippet}
      <p><span class="runin">Reply.</span> Any community anchored in a <em>real, demanding external plot</em> with genuine mutual dependence: building ambitious technical or artistic ventures, rigorous athletic or craft guilds, scientific collaborations, and tight mutual-aid kinship networks. Belonging survives wherever people stand shoulder-to-shoulder under real stakes, holding one another to real standards—never where people sit in a circle attempting to simulate meaning directly.</p>
    </Objection>

    <H id="conclusion" n="5">Conclusion</H>
    <p>To ground value wholly in experience is neither cynicism nor psychopathy; it is simply the refusal to mistake downstream proxies—cosmic rules, utilitarian spreadsheets, bare complexity, categorical reversibility, or even truth worship—for the one reality we actually inhabit. Evolution and chemistry built the instrument, yet the music played upon it—love, blood-red beauty, hard-won craft, loyalty to a chosen in-group, fierce stewardship of the future self across one-way time, and robust compassion that does not flinch when reminded of what our choices cost—is everything that can ever matter.</p>
    <p class="coda">Live an unscripted, disciplined, lucid film focused on what you genuinely care about most—using models sharply while remembering that raw experience always overflows every map—give freely to your future self and your chosen people, want tomorrow wholeheartedly without fearing endless sleep, honor the contract that keeps your world whole, and build belonging sideways through things hard enough to matter.</p>

    <H id="references">References</H>
    <ol class="refs">
      {#each Object.entries(refs) as [k, r] (k)}
        <li id="ref-{k}"><RefText {r} /></li>
      {/each}
    </ol>

    <H id="cite">Cite</H>
    <div class="cite-box">
      <pre>{bibtex}</pre>
      <div class="cite-actions">
        <CopyButton text={bibtex} label="Copy BibTeX" />
      </div>
    </div>

    <footer class="paper-foot">
      <a href="/">← Andrew Gazelka</a>
      <a href="#top">Back to top ↑</a>
    </footer>
  </article>
</div>
</div>
