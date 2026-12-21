"""Read active case-study hero headings. No network or file writes."""
from html.parser import HTMLParser
from pathlib import Path
import json, re, sys

class Hero(HTMLParser):
    def __init__(self):
        super().__init__()
        self.inside = False
        self.tag = None
        self.fields = {'h1': [], 'h2': []}

    def handle_starttag(self, tag, attrs):
        if tag == 'header':
            self.inside = 'hero-text' in (dict(attrs).get('class') or '').split()
        if self.inside and tag in self.fields:
            self.tag = tag
            self.fields[tag].append('')
        elif self.tag and tag == 'br':
            self.handle_data(' ')

    def handle_data(self, data):
        if self.tag:
            self.fields[self.tag][-1] += data

    def handle_endtag(self, tag):
        if tag == self.tag or tag == 'header':
            self.tag = None
        if tag == 'header':
            self.inside = False

def read(path):
    parser = Hero()
    parser.feed(path.read_text(encoding='utf-8'))
    parser.close()
    result = {}
    for tag, items in parser.fields.items():
        value = ' '.join(items[0].split()) if len(items) == 1 else ''
        if not value or re.fullmatch(r'(?i)(?:.*\s)?intro|tbd|todo|\[.*\]|lorem ipsum.*', value):
            print(f'Skipped {path.parent.name} {tag}: missing, duplicate or placeholder', file=sys.stderr)
        else:
            result[tag] = value
    return result

if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    mapping = json.loads((here / 'figma-headings.json').read_text())
    projects = mapping['projects']
    emit = '--figma' in sys.argv
    selected = [arg for arg in sys.argv[1:] if arg != '--figma'] or list(projects)
    if set(selected) - projects.keys():
        sys.exit('Unknown project. Use a folder name from figma-headings.json.')
    mapping['projects'] = {slug: {**projects[slug], 'copy': read(
        here.parent / 'dist' / 'work' / slug / 'index.html')} for slug in selected}
    payload = json.dumps(mapping, ensure_ascii=False)
    template = '''const source=PAYLOAD;
const page=await figma.getNodeByIdAsync(source.page);
if(page?.type!=="PAGE")throw Error("Missing target page");
await page.loadAsync();
const changes=[],checked=[],skipped=[],frames=[];
for(const [slug,item] of Object.entries(source.projects)){
 for(const target of [item,...(item.variants||[])]){
 const frame=await figma.getNodeByIdAsync(target.frame);
 if(frame?.type!=="FRAME"||frame.parent?.id!==page.id||!["🟠","🟢"].some(marker=>frame.name.trim().endsWith(marker))){
 skipped.push(target.frame);continue;
 }
 frames.push(frame);
 for(const tag of ["h1","h2"]){
 const value=item.copy[tag];if(!value){skipped.push(slug+" "+tag);continue;}
 const t=await figma.getNodeByIdAsync(target[tag]);
 if(t?.type!=="TEXT"||t.parent?.parent?.parent?.id!==frame.id||t.fontName===figma.mixed||t.getStyledTextSegments(["fontName","fontSize","fills","textStyleId","hyperlink"]).length!==1||!["HEIGHT","WIDTH_AND_HEIGHT"].includes(t.textAutoResize))throw Error("Review layer "+target[tag]);
 checked.push([t,value,frame]);
 if(t.characters!==value)changes.push([t,value]);
 }
 }}
await Promise.all(changes.map(([t])=>figma.loadFontAsync(t.fontName)));
for(const [t,value] of changes)t.characters=value;
const issues=[];
for(const [t,value,frame] of checked){
 const box=t.absoluteBoundingBox,outer=frame.absoluteBoundingBox;
 if(t.characters!==value||!box||!outer||box.x<outer.x-1||box.y<outer.y-1||box.x+box.width>outer.x+outer.width+1||box.y+box.height>outer.y+outer.height+1)issues.push(t.id);
}
return {frames:frames.length,verified:checked.length,mutatedNodeIds:changes.map(([t])=>t.id),skipped,issues};'''
    print(template.replace('PAYLOAD', payload, 1) if emit else payload)
