#!/usr/bin/env python3
"""Check public packaging only; this does not execute behavioral evaluations."""
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata
from urllib.parse import unquote

PACKAGE=Path(__file__).resolve().parents[1]
ROOT=PACKAGE.parent
REQUIRED=['SKILL.md','README.md','templates/CANDIDATE_CONTEXT.template.md','examples/CANDIDATE_CONTEXT.example.md','tests/README.md','tests/scenarios.json','tests/check_package.py']

def run():
    for name in REQUIRED:
        assert (PACKAGE/name).is_file(), f'Missing {name}'
    skill=(PACKAGE/'SKILL.md').read_text()
    assert skill.startswith('---\n')
    metadata=skill.split('---',2)[1]
    assert re.search(r'^name: job-opportunity-assessment$',metadata,re.M)
    description=re.search(r'^description: (.+)$',metadata,re.M)
    assert description and 0<len(description[1])<=1024
    checked=0
    for path in [ROOT/'README.md', *PACKAGE.rglob('*.md')]:
        source=path.read_text()
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',source):
            if re.match(r'[a-z][a-z0-9+.-]*:',target,re.I): continue
            filepart,_,anchor=target.partition('#')
            dest=(path.parent/unquote(filepart)).resolve() if filepart else path.resolve()
            assert dest.is_relative_to(ROOT.resolve()), f'Link escapes collection: {path.name}'
            assert dest.is_file(), f'Broken file link in {path.name}: {target}'
            if anchor:
                headings=re.findall(r'^#{1,6}\s+(.+?)\s*#*$',dest.read_text(),re.M)
                slugs=[re.sub(r'[^\w\- ]','',unicodedata.normalize('NFC',h).lower()).replace(' ','-') for h in headings]
                assert unquote(anchor) in slugs, f'Broken anchor in {path.name}: {target}'
            checked+=1
    data=json.loads((PACKAGE/'tests/scenarios.json').read_text())
    assert data['schema_version']==1 and data['classification']=='synthetic-evaluation'
    ids=set(); modes=set()
    for case in data['scenarios']:
        assert case['id'] not in ids; ids.add(case['id'])
        assert case['mode'] in {'ASSESS','INITIALIZE','UPDATE','VALIDATE'}; modes.add(case['mode'])
        assert case['title'] and case['request'] and case['must'] and case['must_not']
        assert all(isinstance(x,str) and x for x in case['must']+case['must_not'])
    assert modes=={'ASSESS','INITIALIZE','UPDATE','VALIDATE'}
    # Check ignore semantics in an isolated Git repo; never write private fixtures to the checkout.
    with tempfile.TemporaryDirectory(prefix='job-skill-ignore-') as directory:
        temp=Path(directory)
        subprocess.run(['git','init','-q',str(temp)],check=True)
        (temp/'.gitignore').write_bytes((ROOT/'.gitignore').read_bytes())
        private=['CANDIDATE_CONTEXT.md','x/CANDIDATE_CONTEXT.md','private/cv.txt','x/private/notes.md','assessments/report.md','candidate-data/cv.pdf','x/candidate-contexts/context.md','evaluation-runs/output.json']
        public=['job-opportunity-assessment/SKILL.md','job-opportunity-assessment/templates/CANDIDATE_CONTEXT.template.md','job-opportunity-assessment/examples/CANDIDATE_CONTEXT.example.md','job-opportunity-assessment/tests/scenarios.json']
        for name in private+public:
            result=subprocess.run(['git','-C',str(temp),'check-ignore','--no-index','-q',name],check=False)
            assert result.returncode in (0,1)
            assert (result.returncode==0)==(name in private), f'Unexpected ignore behavior: {name}'
    print(json.dumps({'result':'pass','required_files':len(REQUIRED),'local_links':checked,'scenarios':len(ids),'modes':sorted(modes),'ignore_checks':len(private+public),'behavioral_evaluations_executed':0}))

if __name__=='__main__':
    run()
