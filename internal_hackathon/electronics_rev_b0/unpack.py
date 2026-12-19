from pathlib import Path
import gzip
p=Path(__file__).resolve().parent
(p/'generate.py').write_bytes(gzip.decompress((p/'generate.py.gz').read_bytes()))
