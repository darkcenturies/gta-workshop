"""Align exact authored subtitle sentences to independently transcribed words.

Input: the local speech-check JSON with scene/file/expected/words. Recognition
must match the complete normalized text; mismatches stop instead of guessing.
"""
import argparse,hashlib,json,re
from pathlib import Path

def normal(text):
    text=re.sub(r'\b20\b','twenty',text.lower())
    return re.sub('[^a-z0-9]','',text)

def cues(text,words):
    heard=''.join(normal(w['word']) for w in words)
    if normal(text)!=heard:raise ValueError('Spoken-word alignment requires review: '+text)
    spans=[];offset=0
    for word in words:
        count=len(normal(word['word']));spans.append((offset,offset+count,word));offset+=count
    result=[];position=0
    for match in re.finditer(r'[^.!?]+[.!?]?',text):
        sentence=match.group().strip()
        if not sentence:continue
        end=position+len(normal(sentence));covered=[v[2] for v in spans if v[1]>position and v[0]<end]
        if not covered:raise ValueError('Sentence has no timed words')
        result.append(dict(begin=max(0,covered[0]['start']-.06),end=covered[-1]['end']+.08,text=sentence));position=end
    for left,right in zip(result,result[1:]):left['end']=min(left['end'],right['begin'])
    if any(v['end']<=v['begin'] for v in result):raise ValueError('Recognition has zero-length sentence timestamps')
    return result

def align(report,voices,pattern='*'):
    rows=json.loads(report.read_text(encoding='utf-8-sig'))['lines'];count=0
    folders = sorted(d for d in voices.iterdir() if d.match(pattern) and (d/'manifest.json').is_file())
    if not folders:raise ValueError('No matching scene manifests')
    edits = []
    for folder in folders:
        if folder.is_symlink() or (folder/'manifest.json').is_symlink():raise ValueError('Expected local scene files')
        path=folder/'manifest.json';manifest=json.loads(path.read_text(encoding='utf-8-sig'))
        for line in manifest:
            if Path(line['file']).name != line['file']:raise ValueError('Expected a take filename')
            row=next(r for r in rows if r['scene']==folder.name and r['file']==line['file'])
            if row['expected']!=line['text']:raise ValueError('Speech report belongs to another script')
            if row.get('audio_sha256') and row['audio_sha256']!=hashlib.sha256((folder/line['file']).read_bytes()).hexdigest():raise ValueError('Speech report belongs to another audio take')
            line['cues']=cues(line['text'],row['words']);count+=len(line['cues'])
        edits.append((path, manifest))
    for path, manifest in edits:
        path.write_text(json.dumps(manifest,indent=2)+'\n', encoding='utf-8')
    return count

def main(pattern='*'):
    p=argparse.ArgumentParser();p.add_argument('--report',type=Path,required=True);p.add_argument('--voices',type=Path,required=True)
    a=p.parse_args();print(align(a.report,a.voices,pattern),'spoken sentence cues aligned')


if __name__ == "__main__":
    main()
