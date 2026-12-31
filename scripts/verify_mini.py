from pathlib import Path
import subprocess,tempfile
src=Path(__file__).resolve().parent/'mkfs_builder.c'
# Provide the reviewed public source in this folder before running this optional check.
with tempfile.TemporaryDirectory() as d:
 exe=Path(d)/'mkfs_builder.exe'
 subprocess.run(['gcc',str(src),'-o',str(exe)],cwd=d,check=True)
 result=subprocess.check_output([str(exe),'--image','fs.img','--size-kib','512','--inodes','256'],cwd=d,text=True)
 print(result)
 assert (Path(d)/'fs.img').stat().st_size==524288
 assert 'Total blocks: 128, Inodes: 256, Data blocks: 117' in result
