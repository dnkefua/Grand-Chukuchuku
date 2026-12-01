"""Grand Chuckuchucku - Episode 10 - Rent and Light: picture + mix + subtitles.
usage: python3 build_ep10.py [vox|pic|mix|subs|master|all]
Outputs in W: pic.mp4, mix.wav, clean.mp4 (no text: TikTok source), titled.mp4 (title + end card: YouTube clean master),
ep10.en.srt, ep10.fr.srt, edl.json.
"""
import subprocess, json, os, sys
R = '/mnt/user-data/uploads/Grand-Chukuchuku'
VID = f'{R}/EP10_Board/video'; IMG = f'{R}/EP10_Board/storyboard'; SFX = f'{R}/EP10_Edit/sfx'
A = f'{R}/Audio files'; TTS = f'{R}/Voice recording/EP10_vc'
W = '/home/claude/e10/build'; VOX = '/home/claude/e10/vox'
os.makedirs(W, exist_ok=True); os.makedirs(VOX, exist_ok=True)
FPS = 24
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)

# ---------- voice lines: cut from the full TTS takes at the pauses (checked with silencedetect) ----------
CUTS = {'L01':('TTS_Landlord',0.00,4.95),'L02':('TTS_Ma',0.00,4.75),'L03':('TTS_Zino',0.00,0.95),
        'L04':('TTS_Ma',5.55,12.15),'L05':('TTS_Ma',12.85,16.45),'L06':('TTS_Landlord',4.98,10.25),
        'L07':('TTS_Ma',17.15,20.40),'L08':('TTS_Landlord',10.35,14.60),'L09':('TTS_Ma',20.55,34.85),
        'L10':('TTS_Zino',2.20,3.19),'L11':('TTS_Gideon',0.00,10.61)}
def vox():
    for k,(f,a,b) in CUTS.items():
        d = b-a
        run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{TTS}/{f}.mp3','-af',
             f'atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.015,afade=t=out:st={d-0.03:.3f}:d=0.03','-ac','1',f'{VOX}/{k}.wav'])
FINAL = f'{R}/Voice recording/EP10_vc/final'
LF = {'L01':'L01_LANDLORD','L02':'L02_MA','L03':'L03_ZINO','L04':'L04_MA','L05':'L05_MA','L06':'L06_LANDLORD','L07':'L07_MA','L08':'L08_LANDLORD','L09':'L09_MA','L10':'L10_ZINO','L11':'L11_GIDEON'}
VOXF = {k: f'{FINAL}/{v}.wav' for k, v in LF.items()}
# L01 split in two so each half can sit on the landlord's mouth (r5)
for k,(src,a,b) in {'L01a':('L01',0.0,6.10),'L01b':('L01',6.15,None),'L11a':('L11',0.0,8.40),'L11b':('L11',8.40,None)}.items():
    o=f'{VOX}/{k}.wav'
    if not os.path.exists(o):
        run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',VOXF[src],'-af',f"atrim={a}" + (f":{b}" if b else '') + ",asetpts=PTS-STARTPTS,afade=t=in:d=0.01,areverse,afade=t=in:d=0.03,areverse",o])
    VOXF[k]=o
L = {k: dur(p) for k, p in VOXF.items()}

# ---------- shot list ----------
# (id, kind, src, in-point or (z0,z1) for stills, seconds, [(line, offset)], [(sfx, offset, gain)], options)
V10_CROP = 'crop=1024:576:40:144'   # keeps the chimney lamp on the right edge out of frame
D3 = '/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/3d'   # 3D Veo clips (Flow), 26 Nov
def V3(x): return f'{D3}/EP10_3D_V_{x}.mp4'
SH = [   # r8: no outdoor scene for Ma; Zino brings water in, then the scolding in the house. r5: Ma scolds him first (table), then sends him for water from the door; landlord talks on camera
 ('S01','v','S01_Aerial.mp4',0.0,4.0,[('L01a',0.0)],[],{}),
 ('S02','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/S02_synced.mp4',0.0,7.4,[('L01b',3.85)],[],{}),
 ('V03','v','V03_Zino_sees_empty_buckets.mp4',0.0,5.5,[],[('FEET_RUN',0.1,3.0)],{}),
 ('V06','v',V3('S06c'),4.4,3.5,[],[('FEET_WALK',0.1,2.6)],{}),
 ('LS07','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/LS07_synced.mp4',0.0,7.2,[('L04',0.0)],[],{}),
 ('S08','v','S08_Zino_listening.mp4',0.0,4.3,[('L05',0.0)],[],{}),
 ('LS09','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/LS09_synced.mp4',0.0,3.2,[('L06',0.0)],[],{}),
 ('V10','v',V3('S10'),0.4,3.0,[],[('COINS_TIN',1.3,0.7)],{}),
 ('LS11','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/LS11_synced.mp4',0.0,3.4,[('L07',0.0)],[],{}),
 ('S12','v',V3('S12c'),0.5,4.0,[],[('COINS_TIN',1.6,0.25)],{}),
 ('S13','v',V3('S13'),0.5,4.0,[],[('CLOCK_HEART',0.0,0.3)],{}),
 ('S14','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/S14_synced.mp4',0.0,6.0,[('L08',0.1)],[('FEET_WALK',3.4,2.5)],{}),
 ('LS15','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/LS15_synced.mp4',0.0,7.2,[('L09',0.0)],[],{}),
 ('S16','v',V3('S16'),0.5,3.3,[],[],{}),
 ('S17','v',V3('S17'),0.5,6.3,[('L10',4.6)],[],{}),
 ('S18','v','S18_Box_under_bed.mp4',0.3,4.0,[],[],{}),
 ('V19','v','V19_Zino_coins_in_box.mp4',0.0,5.0,[],[('COINS_TIN',4.3,0.9)],{}),
 ('S20','v','S20_Arey_gate.mp4',0.0,4.8,[],[('RISER',0.0,0.45),('BOOM',4.2,0.3)],{'cue':'slowmo_swell'}),
 ('SCH1','v',V3('SCH1b'),0.3,3.2,[],[],{}),
 ('G1','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/G1c_synced.mp4',0.0,7.9,[('L11a',0.0)],[],{}),
 ('G2','v','/mnt/user-data/uploads/Grand Chuckuchuku/_ep10_tmp/ls/G2c_synced.mp4',0.0,5.0,[('L11b',0.3)],[],{}),   # Gideon (camera on chest) asks for the loan on camera
 ('Z','v',V3('Zc'),2.5,5.3,[],[],{}),   # Zino listens silently, then nods
 ('END','end',None,0.0,4.0,[],[],{}),
 ('BLK','blk',None,0.0,1.0,[],[],{}),
]
t = 0.0; EDL = []
for sid, kind, src, inp, d, lines, sfx, opt in SH:
    EDL.append(dict(id=sid, kind=kind, src=src, inp=inp, dur=d, start=round(t,3), lines=lines, sfx=sfx, opt=opt,
                    cues=[[opt['cue'], 0.0]] if opt.get('cue') else [])); t += d
TOT = round(t, 3)
json.dump(EDL, open(f'{W}/edl.json','w'), indent=1)
st = {e['id']: e['start'] for e in EDL}; en = {e['id']: e['start']+e['dur'] for e in EDL}
print('total', TOT); assert TOT <= 120.0
step = sys.argv[1] if len(sys.argv) > 1 else 'all'

# ---------- picture ----------
if step in ('pic','all'):
    segs = []
    for n, e in enumerate(EDL):
        o = f'{W}/seg{n:02d}_{e["id"]}.mp4'; nf = round(e['dur']*FPS); segs.append(o)
        enc = ['-c:v','libx264','-preset','veryfast','-crf','17','-r',str(FPS),'-pix_fmt','yuv420p','-an','-frames:v',str(nf),o]
        if e['kind'] in ('blk','end'):
            col = 'black' if e['kind']=='blk' else '0x0b0d14'
            run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','lavfi','-i',f'color={col}:s=1920x1080:r={FPS}',*enc])
        elif e['kind'] == 'img':
            z0, z1 = e['inp']
            vf = (f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
                  f"zoompan=z='{z0}+({z1}-{z0})*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s=1920x1080:fps={FPS},setsar=1,format=yuv420p")
            run(['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-t',f"{e['dur']+0.5:.3f}",'-i',e['src'] if e['src'].startswith('/') else f"{IMG}/{e['src']}",'-vf',vf,*enc])
        else:
            pre = e['opt'].get('crop'); spd = e['opt'].get('speed')
            vf = (f"{pre+',' if pre else ''}{f'setpts=PTS*{spd},' if spd else ''}fps={FPS},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,"
                  f"format=yuv420p,tpad=stop_mode=clone:stop_duration=3,trim=end_frame={nf}")
            run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(e['inp']),'-i',e['src'] if e['src'].startswith('/') else f"{VID}/{e['src']}",'-vf',vf,*enc])
    open(f'{W}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
    run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/pic.mp4'])

# ---------- mix ----------
if step in ('mix','all'):
    ins=[]; flt=[]
    def add(p, loop=False):
        if loop: ins.extend(['-stream_loop','-1'])
        ins.extend(['-i',p]); return sum(1 for x in ins if x=='-i')-1
    dl=[]
    for e in EDL:
        for lid, off in e['lines']:
            i=add(VOXF[lid]); ms=int((e['start']+off)*1000)
            flt.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,adelay={ms}|{ms},apad=whole_dur={TOT}[d{i}]'); dl.append(f'[d{i}]')
    flt.append(f"{''.join(dl)}amix=inputs={len(dl)}:normalize=0,atrim=0:{TOT},aformat=channel_layouts=stereo,asplit=3[dlg][k1][k2]")
    # music (De$, owned by the user): Lucky under the open, Own Way under Scene 6 and the ending
    mus=[('06 - Lucky.wav',10.0,0.0,st['LS07']+1.0,1.0,2.0,0.18),
         ('10 - Own Way.wav',30.0,st['S18'],en['S20'],1.2,1.2,0.16),
         ('10 - Own Way.wav',48.0,st['Z'],st['BLK']+0.9,1.0,2.0,0.20)]
    ml=[]
    for n,(f,o,a,b,fi,fo,v) in enumerate(mus):
        i=add(f'{A}/{f}'); Ln=b-a; ms=int(a*1000)
        flt.append(f'[{i}:a]atrim={o}:{o+Ln:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={fi},afade=t=out:st={Ln-fo:.3f}:d={fo},volume={v},adelay={ms}|{ms},apad=whole_dur={TOT}[m{n}]'); ml.append(f'[m{n}]')
    flt.append(f"{''.join(ml)}amix=inputs={len(ml)}:normalize=0,atrim=0:{TOT}[mus]")
    flt.append('[mus][k1]sidechaincompress=threshold=0.02:ratio=8:attack=30:release=400[md]')
    # night street ambience (power cut: no generators of our own), then a lighter morning bed
    al=[]
    for n,(o,a,b,g) in enumerate([(0.0,0.0,en['S20'],1.8),(12.0,st['SCH1'],st['END']+0.5,1.2)]):
        i=add(f'{SFX}/STREET_DUSK.mp3', loop=True); Ln=b-a; ms=int(a*1000)
        flt.append(f'[{i}:a]atrim={o}:{o+Ln:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=1.0,afade=t=out:st={Ln-1.2:.3f}:d=1.2,volume={g},adelay={ms}|{ms},apad=whole_dur={TOT}[a{n}]'); al.append(f'[a{n}]')
    flt.append(f"{''.join(al)}amix=inputs={len(al)}:normalize=0,atrim=0:{TOT}[amb0]")
    flt.append('[amb0][k2]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[amb]')
    sl=[]
    for e in EDL:
        for f,tt,g in e['sfx']:
            i=add(f'{SFX}/{f}.mp3'); ms=int((e['start']+tt)*1000)
            flt.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={ms}|{ms},apad=whole_dur={TOT}[x{i}]'); sl.append(f'[x{i}]')
    flt.append(f"{''.join(sl)}amix=inputs={len(sl)}:normalize=0,atrim=0:{TOT}[fx]")
    flt.append(f'[dlg]volume=1.2[dd];[dd][md][amb][fx]amix=inputs=4:normalize=0,alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{TOT}[out]')
    open(f'{W}/mix.txt','w').write(';\n'.join(flt))
    run(['ffmpeg','-nostdin','-loglevel','error','-y',*ins,'-filter_complex_script',f'{W}/mix.txt','-map','[out]','-ar','48000','-ac','2',f'{W}/mix.wav'])

# ---------- subtitles (English file + French burned in); split at the pauses inside each take ----------
SUB = {   # times relative to each line file (Whisper word timings on EP10.mp4, Gideon x1.053 / Zino x0.96 for the spec speed)
 'L01':[(0.10,3.90,"Madam Teacher said she had a meeting after work.","Madame l'Institutrice a dit qu'elle avait une réunion après le travail."),
        (4.45,6.05,"It's already seven o'clock.","Il est déjà sept heures."),
        (6.25,8.85,"I hope I get my little money this time.","J'espère que j'aurai mon petit argent cette fois.")],
 'L01a':[(0.10,3.90,"Madam Teacher said she had a meeting after work.","Madame l'Institutrice a dit qu'elle avait une réunion après le travail."),
        (4.45,6.05,"It's already seven o'clock.","Il est déjà sept heures.")],
 'L01b':[(0.10,2.70,"I hope I get my little money this time.","J'espère que j'aurai mon petit argent cette fois.")],
 'L02':[(0.15,2.95,"Zi, run and bring me some water.","Zi, cours m'apporter de l'eau."),
        (3.45,4.30,"I'm tired.","Je suis fatiguée.")],
 'L03':[(0.00,1.30,"Okay, Ma.","D'accord, maman.")],
 'L04':[(0.16,2.40,"I came home late and tired,","Je rentre tard et fatiguée,"),
        (2.55,5.95,"and there isn't even a drop of water in the house.","et il n'y a même pas une goutte d'eau dans la maison.")],
 'L05':[(0.27,3.75,"You left the bucket and went to play until night.","Tu as laissé le seau et tu es allé jouer jusqu'à la nuit.")],
 'L06':[(0.00,1.40,"Good evening, Madam.","Bonsoir, Madame."),
        (2.80,4.55,"I've come to collect that little thing.","Je viens chercher la petite affaire.")],
 'L07':[(0.40,3.30,"Yes, Landlord, your money is here.","Oui, propriétaire, votre argent est là.")],
 'L08':[(0.16,3.40,"Thank you, Madam, and have a good night.","Merci, Madame, et bonne nuit.")],
 'L09':[(0.36,4.30,"I don't have the strength to beat you tonight, Zi.","Je n'ai pas la force de te frapper ce soir, Zi."),
        (4.90,6.90,"Everything I had is gone.","Tout ce que j'avais est parti."),
        (7.45,10.90,"There's no money for your lunch tomorrow.","Il n'y a pas d'argent pour ton déjeuner demain."),
        (11.40,14.40,"So when you wake up, just get going.","Alors, quand tu te réveilles, tu pars directement.")],
 'L10':[(0.00,1.20,"Yes, Ma.","Oui, maman.")],
 'L11':[(0.00,4.30,"Zino! I've got a little job. A birthday!","Zino ! J'ai un petit boulot. Un anniversaire !"),
        (4.90,7.80,"But I need a little money for my camera deposit.","Mais il me faut un peu d'argent pour la caution de mon appareil photo."),
        (8.90,12.40,"Can you lend me a little something? I'll pay you back after.","Tu peux me prêter un petit truc ? Je te rembourserai après.")],
 'L11a':[(0.00,4.30,"Zino! I've got a little job. A birthday!","Zino ! J'ai un petit boulot. Un anniversaire !"),
        (4.90,7.80,"But I need a little money for my camera deposit.","Mais il me faut un peu d'argent pour la caution de mon appareil photo.")],
 'L11b':[(0.50,4.00,"Can you lend me a little something? I'll pay you back after.","Tu peux me prêter un petit truc ? Je te rembourserai après.")],
}
def ts(x, ass=False):
    if ass:
        h=int(x//3600); m=int(x%3600//60); s=x%60; return f'{h}:{m:02d}:{s:05.2f}'
    ms=int(round(x*1000)); h=ms//3600000; m=ms%3600000//60000; s=ms%60000//1000; return f'{h:02d}:{m:02d}:{s:02d},{ms%1000:03d}'
if step in ('subs','master','all'):
    ev=[]
    for e in EDL:
        for lid, off in e['lines']:
            for a,b,tx_en,tx_fr in SUB[lid]: ev.append([e['start']+off+a, e['start']+off+b+0.2, tx_en, tx_fr])
    ev.sort()
    for p,q in zip(ev[:-1], ev[1:]): p[1]=min(p[1], q[0]-0.04)
    for lang,ix in (('en',2),('fr',3)):
        open(f'{W}/ep10.{lang}.srt','w',encoding='utf-8').write('\n'.join(f'{n+1}\n{ts(a)} --> {ts(b)}\n{r[ix]}\n' for n,(a,b,*_) in enumerate(ev) for r in [ev[n]]))
    tg, tg1 = st['END'], en['END']
    H = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,DejaVu Sans,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,4,3,8,60,60,120,1
Style: Ep,DejaVu Sans,38,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,3,2,8,60,60,215,1
Style: End,DejaVu Sans,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{ts(0.3,1)},{ts(3.8,1)},Title,,0,0,0,,{{\\fad(400,500)}}GRAND CHUCKUCHUCKU
Dialogue: 0,{ts(0.5,1)},{ts(3.8,1)},Ep,,0,0,0,,{{\\fad(400,500)}}Episode 10 · Rent and Light
Dialogue: 0,{ts(tg+0.2,1)},{ts(tg1,1)},End,,0,0,0,,{{\\fad(400,300)}}{{\\fs40}}TOMORROW\\N{{\\fs72}}EPISODE 11\\N{{\\c&H00D6FF&}}GIDEON'S FIRST GIG
"""
    open(f'{W}/ep10_titles.ass','w',encoding='utf-8').write(H)

# ---------- masters ----------
if step in ('master','all'):
    run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/pic.mp4','-i',f'{W}/mix.wav','-map','0:v','-map','1:a','-c:v','copy',
         '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{W}/clean.mp4'])
    run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/clean.mp4','-vf',f"ass={W}/ep10_titles.ass,format=yuv420p",
         '-c:v','libx264','-preset','medium','-crf','17','-c:a','copy','-movflags','+faststart',f'{W}/titled.mp4'])
print('done', step, TOT)
