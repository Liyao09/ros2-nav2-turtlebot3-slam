import subprocess, time
y, step = -1.5, 0.12
while True:
    req = f'name: "ped1" position: {{x: 1.2, y: {y:.2f}, z: 0}} orientation: {{w: 1.0}}'
    subprocess.run(["gz", "service", "-s", "/world/default/set_pose",
                    "--reqtype", "gz.msgs.Pose", "--reptype", "gz.msgs.Boolean",
                    "--timeout", "2000", "--req", req],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"ped1 y={y:.2f}", flush=True)
    y += step
    if y > 1.5 or y < -1.5:
        step = -step
        y += step
    time.sleep(0.25)
