"""Draft a paper page body from a Typst article (the `article`/`premise`/`proposition`/`argument`/`theorem`
template used in /Volumes/Projects/omni/papers).

    python3 scripts/typst-paper.py paper.typ body.html abstract.html

Writes Svelte markup for the paper's +page.svelte (headings, premise cards, propositions with arguments,
the theorem plate, objections, paragraphs and numbered lists) with citations as <Cite>, cross-references
as xref links, `$math$` kept for the KaTeX preprocessor, and smart quotes. Figures and tables are left as
<!--FIGURE n--> / <!--TABLE n--> markers to build by hand. Review the output: it is a draft.
"""
import re, sys, pathlib

SRC = pathlib.Path(sys.argv[1]).read_text() if __name__ == '__main__' and len(sys.argv) == 4 else ''

def derive_labels(src):
    """prop:* -> Proposition n, ax:* -> premise cards, fig:/tab: -> Figure/Table n, in source order."""
    labels, counts = {}, {'prop': 0, 'fig': 0, 'tab': 0}
    for m in re.finditer(r'<((prop|ax|fig|tab|sec|obj):[\w-]+)>', src):
        lab, kind = m.group(1), m.group(2)
        if lab in labels or kind in ('sec', 'obj'):
            continue
        if kind == 'ax':
            name = re.findall(r'#premise\("([^"]+)"', src[:m.start()])[-1]
            labels[lab] = ('premise-' + lab.split(':')[1], name)
        else:
            counts[kind] += 1
            word = {'prop': 'Proposition', 'fig': 'Figure', 'tab': 'Table'}[kind]
            labels[lab] = (f'{ {"prop": "prop", "fig": "figure", "tab": "table"}[kind]}-{counts[kind]}', f'{word} {counts[kind]}')
    return labels


LABELS = derive_labels(SRC)


def math(tex):
    tex = tex.replace('dif ', '\\mathrm{d}').replace('\\/', '/').replace('succ_t', '\\succ_t')
    return '$' + tex.strip() + '$'


def conv(s):
    s = s.strip()
    holes = []

    def hold(x):
        holes.append(x)
        return f'\x00{len(holes) - 1}\x00'

    s = re.sub(r'\$(.+?)\$', lambda m: hold(math(m.group(1))), s)
    s = re.sub(r'`([^`]+)`', lambda m: hold(f'<code>{m.group(1)}</code>'), s)
    s = re.sub(r'#cite\(<(\w+)>, form: "prose"\)', lambda m: hold(f'<Cite k="{m.group(1)}" prose />'), s)
    s = re.sub(r'@((?:prop|fig|tab|ax|sec):\w+)',
               lambda m: hold(f'<a class="xref" href="#{LABELS[m.group(1)][0]}">{LABELS[m.group(1)][1]}</a>'), s)
    s = re.sub(r'@([a-z]+\d{4})((?:\s+@[a-z]+\d{4})*)',
               lambda m: hold('<Cite k="' + ' '.join(re.findall(r'[a-z]+\d{4}', m.group(0))) + '" />'), s)
    assert '@' not in s and '#' not in s and '<' not in s and '>' not in s, s[:200]
    # Smart quotes.
    s = re.sub(r'(^|[\s(\[—])"', '\\1“', s)
    s = s.replace('"', '”').replace("'", '’')
    s = re.sub(r'\*([^*]+)\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w])_([^_]+?)_(?![\w])', r'<em>\1</em>', s)
    assert '_' not in s.replace('\x00', ''), s[:200]
    s = re.sub(r'\x00(\d+)\x00', lambda m: holes[int(m.group(1))], s)
    assert '{' not in re.sub(r'\$[^$]*\$', '', s), s[:200]
    return s


def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def block_end(src, i):
    """src[i] == '['; return index just past the matching ']'."""
    depth = 0
    for j in range(i, len(src)):
        if src[j] == '[':
            depth += 1
        elif src[j] == ']':
            depth -= 1
            if depth == 0:
                return j + 1
    raise ValueError('unbalanced')


def paras(content, ind='      '):
    """Paragraphs and numbered lists -> list of HTML blocks."""
    out = []
    for chunk in re.split(r'\n\s*\n', content.strip()):
        lines = [l.strip() for l in chunk.strip().split('\n')]
        items, text = [], []
        for l in lines:
            if re.match(r'\d+\. ', l):
                items.append(re.sub(r'^\d+\. ', '', l))
            elif items:
                items[-1] += ' ' + l
            else:
                text.append(l)
        if text:
            out.append(('p', conv(' '.join(text))))
        if items:
            out.append(('ol', [conv(x) for x in items]))
    return out


def render(blocks, ind, first_runin=None, qed=False, lede=False):
    html = []
    for k, (kind, val) in enumerate(blocks):
        last = k == len(blocks) - 1
        end = '<span class="qed" aria-label="End of argument">□</span>' if (qed and last) else ''
        if kind == 'p':
            pre = f'<span class="runin">{first_runin}</span> ' if (first_runin and k == 0) else ''
            cls = ' class="lede"' if (lede and k == 0) else ''
            html.append(f'{ind}<p{cls}>{pre}{val}{end}</p>')
        else:
            lis = '\n'.join(f'{ind}  <li>{v}{end if j == len(val) - 1 else ""}</li>' for j, v in enumerate(val))
            html.append(f'{ind}<ol class="three">\n{lis}\n{ind}</ol>')
    return '\n'.join(html)


def run():
    body = SRC[SRC.index('= Introduction'):SRC.index('#pagebreak()')]
    abstract = SRC[SRC.index('abstract: [') + len('abstract: ['):]
    abstract = abstract[:abstract.index('\n  ],')]

    out = []
    sec = 0
    sub = 0
    prop = 0
    obj = 0
    i = 0
    pending_premises = []
    first_para_done = False

    while i < len(body):
        rest = body[i:]
        if rest.startswith('\n') or rest.startswith(' '):
            i += 1
            continue
        line = rest.split('\n', 1)[0]
        if line.startswith('= '):
            title = line[2:].strip()
            sec += 1
            sub = 0
            out.append(f'\n    <H id="{slug(title)}" n="{sec}">{conv(title)}</H>')
            i += len(line)
            continue
        if line.startswith('== '):
            title = line[3:].strip()
            sub += 1
            n = f'{sec}.{sub}'
            # Section runs to next heading.
            nxt = re.search(r'\n=+ ', rest[len(line):])
            content = rest[len(line):len(line) + nxt.start()] if nxt else rest[len(line):]
            i += len(line) + len(content)
            if title.startswith('Objection'):
                obj += 1
                m = re.match(r'\s*_Critique\._\s*(.*?)\n\s*\n?_Reply\._\s*(.*)', content, re.S)
                crit, reply = m.group(1), m.group(2)
                t = conv(title.replace('"', '"'))
                out.append(f'\n    <Objection id="objection-{obj}" n="{n}" title="{t}">\n      {{#snippet critique()}}\n        {conv(crit)}\n      {{/snippet}}\n'
                           + render(paras(reply), '      ', first_runin='Reply.') + '\n    </Objection>')
            else:
                out.append(f'\n    <H id="{slug(title.split(":")[0])}" n="{n}" level={{3}}>{conv(title)}</H>\n' + render(paras(content), '    '))
            continue
        if line.startswith('#premise('):
            m = re.match(r'#premise\("([^"]+)", "([^"]+)"\)\[', rest)
            a = m.end() - 1
            b = block_end(rest, a)
            lab = re.match(r'\s*<([\w:]+)>', rest[b:])
            pid = LABELS[lab.group(1)][0]
            pending_premises.append((pid, m.group(1), m.group(2), conv(' '.join(rest[a + 1:b - 1].split()))))
            i += b + lab.end()
            # Flush both premises together.
            if len(pending_premises) == 2:
                cards = '\n'.join(
                    f'      <Axiom id="{pid}" n="{["I", "II"][k]}" kicker="{kick}" title="{name}">\n        {txt}\n      </Axiom>'
                    for k, (pid, kick, name, txt) in enumerate(pending_premises))
                out.append(f'\n    <div class="axioms premises">\n{cards}\n    </div>')
            continue
        if line.startswith('#proposition('):
            prop += 1
            m = re.match(r'#proposition\("([^"]+)"\)\[', rest)
            a = m.end() - 1
            b = block_end(rest, a)
            claim = conv(' '.join(rest[a + 1:b - 1].split()))
            lab = re.match(r'\s*<([\w:]+)>', rest[b:])
            j = b + lab.end()
            arg = re.match(r'\s*#argument\[', rest[j:])
            a2 = j + arg.end() - 1
            b2 = block_end(rest, a2)
            argument = rest[a2 + 1:b2 - 1]
            title = m.group(1).replace('"', '"')
            out.append(f'\n    <Prop id="prop-{prop}" n={{{prop}}} title="{conv(title)}">\n      {{#snippet claim()}}\n        {claim}\n      {{/snippet}}\n'
                       + render(paras(argument), '      ', first_runin='Argument.', qed=True) + '\n    </Prop>')
            i += b2
            continue
        if line.startswith('#figure('):
            # Find the label after the figure call.
            depth = 0
            for j, ch in enumerate(rest):
                if ch == '(':
                    depth += 1
                elif ch == ')':
                    depth -= 1
                    if depth == 0:
                        break
            lab = re.match(r'\s*<([\w:]+)>', rest[j + 1:])
            out.append(f'\n    <!--{LABELS[lab.group(1)][1].upper()}-->')
            i += j + 1 + lab.end()
            continue
        if line.startswith('#theorem('):
            m = re.match(r'#theorem\("([^"]+)"\)\[', rest)
            a = m.end() - 1
            b = block_end(rest, a)
            out.append(f'''
        <section class="theorem" id="theorem">
          <div class="theorem-mark" aria-hidden="true"></div>
          <div class="kicker">Theorem</div>
          <h3 class="theorem-title">{m.group(1)}</h3>
          <p class="claim">
            {conv(' '.join(rest[a + 1:b - 1].split()))}
          </p>
        </section>''')
            i += b
            continue
        # Paragraph up to blank line or next directive.
        m = re.search(r'\n\s*\n|\n(?=[=#])', rest)
        para = rest[:m.start()] if m else rest
        i += len(para)
        lede = not first_para_done
        first_para_done = True
        out.append(render(paras(para), '    ', lede=lede))


    return out, abstract

if __name__ == '__main__':
  if len(sys.argv) != 4:
      sys.exit('usage: typst-paper.py paper.typ body.html abstract.html (never writes .typ files)')
  out, abstract = run()
  src, body_out, abstract_out = (pathlib.Path(a).resolve() for a in sys.argv[1:4])
  if src in (body_out, abstract_out) or src.suffix != '.typ' or body_out.suffix == '.typ' or abstract_out.suffix == '.typ':
      sys.exit('usage: typst-paper.py paper.typ body.html abstract.html (never writes .typ files)')
  body_out.write_text('\n'.join(out) + '\n')
  abstract_out.write_text(conv(' '.join(abstract.split())) + '\n')
