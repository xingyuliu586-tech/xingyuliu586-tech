"""Draw the public profile using GitHub's contribution calendar and language byte counts."""
import json, math, os
from collections import Counter
from pathlib import Path
from urllib.request import Request, urlopen
from html import escape

owner = os.environ['GITHUB_REPOSITORY_OWNER']
query = """
query($user:String!, $after:String) {
 user(login:$user) {
  contributionsCollection {contributionCalendar { weeks {contributionDays {date contributionCount}}}}
  repositories(first:100,after:$after,privacy:PUBLIC,isFork:false,ownerAffiliations:[OWNER]) {
   pageInfo {hasNextPage endCursor}
   nodes {name stargazerCount languages(first:100){edges {size node {name}}}}
  }
 }
}"""
repos = []
cursor = None
while True:
    payload = json.dumps(dict(query=query, variables=dict(user=owner, after=cursor))).encode()
    req = Request('https://api.github.com/graphql', payload,
                  {'Authorization': 'Bearer '+os.environ['GH_TOKEN'], 'Content-Type':'application/json'})
    with urlopen(req, timeout=30) as response:
        data = json.load(response)
    if data.get('errors'):
        raise ValueError(data['errors'])
    user = data['data']['user']
    page = user['repositories']
    repos.extend(page['nodes'])
    if not page['pageInfo']['hasNextPage']:
        break
    cursor = page['pageInfo']['endCursor']

weeks = user['contributionsCollection']['contributionCalendar']['weeks']
days = [d for week in weeks for d in week['contributionDays']][-365:]
counts = [day['contributionCount'] for day in days]
assert days and repos
langs = Counter()
for repo in repos:
    if repo['name'].lower() != owner.lower():
        for edge in repo['languages']['edges']:
            langs[edge['node']['name']] += edge['size']
items = langs.most_common(4)
other = sum(langs.values())-sum(n for _, n in items)
if other:
    items.append(('Other',other))

def draw(dark):
    bg,fg,muted,grid = ('#10152e','#eff6ff','#a7badd','#293459') if dark else ('#f2f5ff','#142142','#47567e','#d6def3')
    colors = ['#36c5bf','#8873eb','#f79a64','#5494ee','#b36b95']
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="342" viewBox="0 0 960 342" font-family="Verdana, sans-serif"><title>GitHub activity and language usage</title><rect width="960" height="342" rx="18" fill="{bg}"/>']
    add = lines.append
    def label(x,y,value,size=16,color=fg,weight=400):
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>')
    label(30,35,'CONTRIBUTION CITY',17,fg,700)
    label(702,35,days[0]['date']+'  /  '+days[-1]['date'],15,muted)
    peak = math.log1p(max(counts)) or 1
    for i,n in enumerate(counts):
        col,row=divmod(i+6,7)
        x,y=113+col*15-row*12,139+row*6
        h=round(76*math.log1p(n)/peak) if n else 0
        if n:
            top=colors[2] if h>57 else colors[1] if h>33 else colors[0]
            add(f'<path fill="{top}" d="M{x-7} {y-h}l7 4 7-4v{h}l-7 4-7-4z"/>')
            add(f'<path fill="#121839" opacity=".36" d="M{x} {y-h+4}l7-4v{h}l-7 4z"/>')
        else:
            top=grid
        add(f'<path fill="{top}" stroke="{bg}" stroke-width=".65" d="M{x} {y-h-4}l7 4-7 4-7-4z"/>')
    add(f'<path stroke="{grid}" d="M30 205H930"/>')
    for i,(key,val) in enumerate([('Contributions',sum(counts)),('Active days',sum(bool(x) for x in counts)),('Public repos',len(repos)),('Stars',sum(r['stargazerCount'] for r in repos))]):
        x=30+i*123
        label(x,263,val,30,fg,700)
        label(x,292,key,15,muted)
    x=540
    label(x,241,'LANGUAGES',15,muted,700)
    for i,(name,n) in enumerate(items):
        pct=n/sum(langs.values())
        width=390*pct
        add(f'<rect x="{x:.2f}" y="254" width="{width:.2f}" height="10" fill="{colors[i]}"/>')
        x+=width
        lx,ly=540+i%3*135,292+i//3*26
        add(f'<circle cx="{lx+4}" cy="{ly-5}" r="4" fill="{colors[i]}"/>')
        label(lx+14,ly,f'{name[:10]} {pct:.0%}' if pct>=.01 else name[:10]+' &lt;1%'.replace('&lt;','<'),13)
    Path('assets/activity-'+('dark' if dark else 'light')+'.svg').write_text(''.join(lines)+'</svg>', encoding='utf8')

draw(True)
draw(False)
