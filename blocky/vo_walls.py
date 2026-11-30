# Line-by-line narration for the walls story (run from repo root): pauses between lines, slower meme lines. Writes public/blocky/vo_walls.wav + src/blocky/vo_walls.words.json; fix misheard words by hand after.
import json, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(os.path.expanduser('~/kokoro/kokoro-v1.0.int8.onnx'), os.path.expanduser('~/kokoro/voices-v1.0.bin'))
V = 0.55*k.get_voice_style('am_michael') + 0.45*k.get_voice_style('am_fenrir')
# (text, speed, gap after s)
L = [("In this town, we're surrounded by giant walls.",1.0,0.25),("Outside?",1.0,0.1),("Giants.",0.9,0.35),
 ("Every night, everybody goes out partying.",1.0,0.15),("Except Kai.",0.95,0.3),
 ("Huss.",0.8,0.3),("Huss.",0.8,0.3),("Huss.",0.8,0.4),("While they're out partying, B T W.",1.0,0.45),
 ("Then one night, the wall cracks.",1.0,0.2),("A giant hand reaches in.",1.0,0.3),("Kai grabs his sword, jumps, and swings.",1.05,0.3),
 ("Ahh.",0.8,0.1),("Almost.",0.8,0.25),("Almost!",0.85,0.3),("He misses.",1.0,0.35),
 ("The giant just waves.",1.0,0.15),("He heard about the party.",1.0,0.4),("Now the giants party too.",1.0,0.3),("And Kai?",1.0,0.25),("Still training.",0.95,0.2)]
sr=24000; out=[]; 
for t,s,g in L:
    a,sr=k.create(t,voice=V,speed=s,lang='en-us')
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+600]
    out+= [a, np.zeros(int(g*sr),dtype=a.dtype)]
a=np.concatenate(out); raw='public/blocky/vo_walls_raw.wav'; sf.write(raw,a,sr)
chain='highpass=f=75,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.4:g=3.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7'
subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',chain,'-ar','48000','-ac','1','public/blocky/vo_walls.wav'],check=True); os.remove(raw)
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8')
pcm=subprocess.run(['ffmpeg','-v','error','-i','public/blocky/vo_walls.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
segs,_=m.transcribe(np.frombuffer(pcm,np.int16).astype(np.float32)/32768,word_timestamps=True,language='en',initial_prompt="Huss. Huss. Huss. BTW. Ahh. Almost. Almost!")
w=[{'text':x.word.strip(),'startMs':round(x.start*1000),'endMs':round(x.end*1000),'p':round(x.probability,2)} for s in segs for x in s.words]
json.dump(w,open('src/blocky/vo_walls.words.json','w'),indent=0)
print(len(a)/sr); print(' '.join(f"{x['text']}@{x['startMs']}" for x in w))
