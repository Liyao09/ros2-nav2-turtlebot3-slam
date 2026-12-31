import subprocess, re, time, math
proc=subprocess.Popen(['gz','topic','-e','-t','/world/default/pose/info'],stdout=subprocess.PIPE,text=True,bufsize=1)
buf=''; prev=None; vel=(0,0); last=0
print('ped_track_gt v3 predict running',flush=True)
pat=re.compile(r'name: "ped1"\s+id: \d+\s+position \{\s*x: ([\-0-9.]+)\s*y: ([\-0-9.]+)')
for line in proc.stdout:
    buf+=line
    ms=list(pat.finditer(buf))
    if ms:
        m=ms[-1]; x,y=float(m.group(1)),float(m.group(2)); now=time.time(); buf=buf[m.end():]
        if prev and now-prev[2]>0.05:
            vx,vy=(x-prev[0])/(now-prev[2]),(y-prev[1])/(now-prev[2])
            if math.hypot(vx,vy)<2: vel=(0.7*vel[0]+0.3*vx,0.7*vel[1]+0.3*vy)
        prev=(x,y,now)
        if now-last>=0.5:
            last=now; print(f'ped x={x:.2f} y={y:.2f} vy={vel[1]:.2f} speed={math.hypot(*vel):.2f} pred1s_y={y+vel[1]:.2f} pred2s_y={y+2*vel[1]:.2f}',flush=True)
    if len(buf)>200000: buf=buf[-5000:]
