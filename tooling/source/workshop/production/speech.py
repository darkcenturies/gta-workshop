"""Optional local voice authoring from an authorized synthetic character reference."""
import argparse, hashlib, json
from pathlib import Path


def utterances(scene, per_line=False):
    if per_line:return [{'text':text} for text in scene['lines']]
    return [{'text':' '.join(scene['lines']),'scope':'scene','source_lines':scene['lines']}]


def generate(config, reference, reference_text, output, model_path, direction=None, per_line=False, seed=8762, scene_id=None):
    import torch
    import soundfile as sf
    from qwen_tts import Qwen3TTSModel
    scenes=json.loads(config.read_text())['scenes'];output.mkdir(parents=True,exist_ok=True)
    if scene_id:
        scenes=[s for s in scenes if s['id']==scene_id]
        if not scenes:raise ValueError('Unknown scene: '+scene_id)
    model=Qwen3TTSModel.from_pretrained(str(model_path),device_map='cuda:0',dtype=torch.bfloat16,attn_implementation='sdpa')
    prompt=None if direction else model.create_voice_clone_prompt(ref_audio=str(reference),ref_text=reference_text)
    # A seed does not fix a VoiceDesign speaker. Production scenes reuse one
    # clone prompt and generate the entire briefing without sentence restarts.
    reference_hash=hashlib.sha256(reference.read_bytes()).hexdigest()
    identity=hashlib.sha256((reference_hash+reference_text+str(model_path)+(direction or '')+str(per_line)+str(seed)+'scene-v2').encode()).hexdigest()
    for i,scene in enumerate(scenes):
        key_name = scene['id']
        if not key_name or key_name in ('.','..') or Path(key_name).name != key_name:
            raise ValueError('Expected a scene identifier')
        folder=output/scene['id']
        if folder.is_symlink():raise ValueError('Scene directory must be local')
        folder.mkdir(exist_ok=True);manifest=[]
        if (folder/'manifest.json').is_symlink():raise ValueError('Expected a local manifest')
        for j,utterance in enumerate(utterances(scene,per_line)):
            text=utterance['text']
            key=hashlib.sha256((identity+text).encode()).hexdigest()[:12];name=f'{j+1:02}-{key}.wav';target=folder/name
            if target.is_symlink():raise ValueError('Expected a local take')
            if not target.exists():
                torch.manual_seed(seed)
                if direction:audio,rate=model.generate_voice_design(text=text,language='English',instruct=direction,non_streaming_mode=True,max_new_tokens=2000)
                else:audio,rate=model.generate_voice_clone(text=text,language='English',voice_clone_prompt=prompt,non_streaming_mode=True,max_new_tokens=2000)
                sf.write(target,audio[0],rate,subtype='PCM_16')
            info=sf.info(target);manifest.append({**utterance,'file':name,'seconds':info.duration,'reference_sha256':reference_hash,'generation':'voice-design' if direction else 'shared-reference-clone','model':str(model_path),'seed':seed})
            print(scene['id'],name,info.duration,flush=True)
        (folder/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--reference-json',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--model',type=Path,required=True)
    p.add_argument('--voice-design',action='store_true')
    p.add_argument('--per-line',action='store_true',help='Legacy auditions only; default is one continuous take per scene')
    p.add_argument('--seed',type=int,default=8762)
    p.add_argument('--scene',help='Regenerate a complete scene rather than patching individual sentences')
    a=p.parse_args();reference=json.loads(a.reference_json.read_text())
    generate(a.config,a.reference,reference['text'],a.output,a.model,reference['direction'] if a.voice_design else None,a.per_line,a.seed,a.scene)


if __name__ == "__main__":
    main()
