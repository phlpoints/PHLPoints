#!/usr/bin/env python3
"""Fill the home page "PHL Strategies" box with the four newest strategies.
Run after adding a strategy card to strategies/index.html (newest card first)."""
import re, html
SHORT = {
 '/strategies/aa-loyalty-program-changes-2027/': 'AA Loyalty Program Changes',
 '/strategies/what-are-bonus-miles/': 'What Are Bonus Miles?',
 '/strategies/flying-without-status/': 'Flying Without Status',
 '/strategies/chase-sapphire-amex-platinum-phl/': 'Chase Sapphire and Amex Platinum',
 '/strategies/aa-status-changes-you/': 'How AA Status Changes You',
 '/strategies/commit-to-american-airlines/': 'Commit to American Airlines',
}
s = open('strategies/index.html').read()
cards = re.findall(r'<a class="strat-card" href="(/strategies/[^"]+)">.*?<h3>(.*?)</h3>', s, re.S)[:4]
def label(u, t):
    if u in SHORT: return SHORT[u]
    t = html.unescape(re.sub('<[^>]+>', '', t))
    return re.split(r'[:(]', t)[0].strip()
items = ''.join(f'<li><a href="{u}">{html.escape(label(u,t))}<span aria-hidden="true">→</span></a></li>' for u, t in cards)
h = open('index.html').read()
new, n = re.subn(r'(<ul class="path-list" id="home-strategies">).*?(</ul>)', lambda m: m.group(1) + items + m.group(2), h, flags=re.S)
assert n == 1, 'home-strategies list not found'
open('index.html', 'w').write(new)
print('Home strategies:', [label(u, t) for u, t in cards])
