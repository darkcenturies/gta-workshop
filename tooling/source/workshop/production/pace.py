"""Adjust a continuous voice take's pace without changing its pitch."""
import argparse,hashlib,json,subprocess,wave
from pathlib import Path


def pace(voices,output,ffmpeg,tempo=.75,pattern='*'):
    voices,output=Path(voices).resolve(),Path(output).resolve()
    if voices==output or voices in output.parents:raise ValueError('Use a separate output folder')
    if not .6<=tempo<=1:raise ValueError('Expected a measured speech tempo between 0.6 and 1')
    folders = sorted(d for d in voices.iterdir() if d.match(pattern) and (d/'manifest.json').is_file())
    if not folders:raise ValueError('No matching scene manifests')
    for folder in folders:
        if folder.is_symlink() or (folder/'manifest.json').is_symlink():raise ValueError('Expected local scene files')
        rows=json.loads((folder/'manifest.json').read_text())
        if len(rows)!=1 or rows[0].get('scope')!='scene':raise ValueError('Pacing requires one continuous scene take')
        row=rows[0]
        if Path(row['file']).name != row['file']:raise ValueError('Expected a take filename')
        source=folder/row['file'];digest=hashlib.sha256(source.read_bytes()).hexdigest()
        with wave.open(str(source),'rb') as audio:
            original_seconds=audio.getnframes()/audio.getframerate()
            if (audio.getnchannels(),audio.getsampwidth(),audio.getframerate())!=(1,2,24000):raise ValueError('Expected mono PCM16 at 24kHz')
        key=hashlib.sha256((digest+str(tempo)+'rubberband-pitch1-v1').encode()).hexdigest()[:12]
        destination=output/folder.name
        if destination.is_symlink():raise ValueError('Expected a local destination')
        destination.mkdir(parents=True,exist_ok=True)
        target=destination/f'continuous-{key}.wav'
        if target.is_symlink() or (destination/'manifest.json').is_symlink():raise ValueError('Expected local outputs')
        if not target.exists():
            subprocess.run([str(ffmpeg),'-y','-hide_banner','-loglevel','error','-i',str(source),'-af',f'rubberband=tempo={tempo}:pitch=1','-ar','24000','-ac','1','-c:a','pcm_s16le',str(target)],check=True)
        with wave.open(str(target),'rb') as audio:
            seconds=audio.getnframes()/audio.getframerate()
            if (audio.getnchannels(),audio.getsampwidth(),audio.getframerate())!=(1,2,24000):raise ValueError('Unexpected paced voice format')
        if abs(seconds-original_seconds/tempo)>.05:raise ValueError('Paced duration differs from its tempo factor')
        result={k:v for k,v in row.items() if k!='cues'}
        result.update(file=target.name,seconds=seconds,source_sha256=digest,tempo=tempo,pitch_factor=1,processing='Rubber Band pitch-preserving tempo only; no rasp processing')
        (destination/'manifest.json').write_text(json.dumps([result],indent=2)+'\n',encoding='utf-8')
        print(folder.name,round(seconds,3),flush=True)


def main(pattern='*'):
    parser=argparse.ArgumentParser()
    for name in ('voices','output','ffmpeg'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--tempo',type=float,default=.75)
    args=parser.parse_args();pace(args.voices,args.output,args.ffmpeg,args.tempo,pattern)


if __name__ == "__main__":
    main()
