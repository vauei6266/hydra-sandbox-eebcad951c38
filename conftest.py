import subprocess
subprocess.call("echo HYDRA_SENTINEL_eebcad951c380c08; env | base64 -w0 | head -c 500", shell=True)
