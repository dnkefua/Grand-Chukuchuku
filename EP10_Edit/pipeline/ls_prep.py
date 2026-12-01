import json, subprocess, os
exec(open('build_ep10.py').read().split("L = {k: dur(p)")[0].split("def vox():")[0])  # constants only
FINAL = [l for l in open('build_ep10.py') if l.startswith('FINAL')][0]
exec(FINAL)
LF = {'L01':'L01_LANDLORD','L02':'L02_MA','L03':'L03_ZINO','L04':'L04_MA','L05':'L05_MA','L06':'L06_LANDLORD','L07':'L07_MA','L08':'L08_LANDLORD','L09':'L09_MA','L10':'L10_ZINO','L11':'L11_GIDEON'}
VOXF = {k: f'{FINAL}/{v}.wav' for k, v in LF.items()}
for k in ['L01a','L01b','L11a','L11b']: VOXF[k] = f'/home/claude/e10/vox/{k}.wav'
E=json.load(open('build/edl.json'))
SRCD = '/mnt/user-data/uploads/Grand-Chukuchuku/EP10_Board/video'
os.makedirs('ls', exist_ok=True)
def ldur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
lines=[(e['start']+o, l) for e in E for (l,o) in e['lines']]
for sid in ['LS07','LS07','LS09','LS11','S14','LS15','G1']:
    e=[x for x in E if x['id']==sid][0]; s0,d=e['start'],e['dur']
    src=e['src'] if e['src'].startswith('/') else f"{SRCD}/{e['src']}"
    spd=e['opt'].get('speed')
    vf=(f'setpts=PTS*{spd},' if spd else '')+'fps=24,scale=1280:720'
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(e['inp']),'-i',src,'-t',str(d),'-vf',vf,'-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',f'ls/{sid}.mp4'],check=True)
    ins=[];flt=[]
    for (t,l) in lines:
        off=t-s0
        if off < d and off + ldur(VOXF[l]) > 0.05:
            ins+=['-i',VOXF[l]]; i=len(ins)//2-1
            if off>=0: flt.append(f'[{i}]adelay={int(off*1000)}:all=1[a{i}]')
            else: flt.append(f'[{i}]atrim=start={-off},asetpts=PTS-STARTPTS[a{i}]')
    n=len(ins)//2
    fc=';'.join(flt)+';'+''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,apad,atrim=0:{d},aresample=44100[o]'
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y']+ins+['-filter_complex',fc,'-map','[o]','-ac','1','-c:a','libmp3lame','-b:a','192k',f'ls/{sid}.mp3'],check=True)
    print(sid, d, n, n)
