import subprocess, re, time, math, struct
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, PointField
rclpy.init(); node=Node('ped_pred_cloud')
pub=node.create_publisher(PointCloud2,'/ped_pred_cloud',10)
proc=subprocess.Popen(['gz','topic','-e','-t','/world/default/pose/info'],stdout=subprocess.PIPE,text=True,bufsize=1)
buf=''; prev=None; vel=(0,0); last=0
print('ped_pred_cloud running',flush=True)
pat=re.compile(r'name: "ped1"\s+id: \d+\s+position \{\s*x: ([\-0-9.]+)\s*y: ([\-0-9.]+)')
for line in proc.stdout:
    buf+=line; ms=list(pat.finditer(buf))
    if ms:
        m=ms[-1]; x,y=float(m.group(1)),float(m.group(2)); now=time.time(); buf=buf[m.end():]
        if prev and now-prev[2]>0.05:
            vx,vy=(x-prev[0])/(now-prev[2]),(y-prev[1])/(now-prev[2])
            if math.hypot(vx,vy)<2: vel=(0.7*vel[0]+0.3*vx,0.7*vel[1]+0.3*vy)
        prev=(x,y,now)
        px,py=x+vel[0],y+vel[1]
        pts=[]
        for r in (0,0.1,0.2,0.25):
            for a in range(0,360,30):
                pts.append((px+r*math.cos(math.radians(a)),py+r*math.sin(math.radians(a)),0.5))
        msg=PointCloud2(); msg.header.frame_id='map'; msg.header.stamp=node.get_clock().now().to_msg()
        msg.height=1; msg.width=len(pts); msg.is_dense=True; msg.is_bigendian=False
        msg.fields=[PointField(name=n,offset=i*4,datatype=PointField.FLOAT32,count=1) for i,n in enumerate('xyz')]
        msg.point_step=12; msg.row_step=12*len(pts)
        msg.data=b''.join(struct.pack('fff',*p) for p in pts)
        pub.publish(msg)
        if now-last>=1:
            last=now; print(f'pred cloud center=({px:.2f},{py:.2f}) vy={vel[1]:.2f}',flush=True)
    if len(buf)>200000: buf=buf[-5000:]
