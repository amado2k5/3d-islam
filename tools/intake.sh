#!/usr/bin/env bash
# Usage: tools/intake.sh <id> <meshy-file> [version]
# Validates and repairs an incoming Meshy export and renders a poster. Never publishes anything.
set -euo pipefail
id="$1"; src="$2"; ver="${3:-$(basename "${src%.*}")}"
root="$(cd "$(dirname "$0")/.." && pwd)"; out="$root/build/$id/$ver"
mkdir -p "$out"
set +e
python3 "$root/tools/validate_mesh.py" "$src" --out "$out" --name "$id" > "$out/stdout.json"
code=$?
set -e
python3 - "$out" <<'EOF'
import json,sys
r=json.load(open(sys.argv[1]+"/report.json")) if __import__("os").path.exists(sys.argv[1]+"/report.json") else json.load(open(sys.argv[1]+"/stdout.json"))
print("VERDICT:", r.get("verdict", "LOAD ERROR"), "(publishable: never automatic)")
raw=r.get("raw",{}); print("raw: tris=%s watertight=%s bodies=%s nonmanifold=%s extents=%s"%(raw.get("triangles"),raw.get("watertight"),raw.get("bodies"),raw.get("non_manifold_edges"),raw.get("extents_mm")))
for t,v in r.get("results",{}).items():
    w=v.get("wall_thickness_mm") or {}
    print(f"{t}: {v['verdict']} extents={v['extents_mm']} bodies={v['bodies']} wall_p01={round(w.get('p01',0),2)} fails={v['fails']} warnings={v['warnings']}")
EOF
# Poster render for visual review
mkdir -p "$root/build/_render/data" "$root/build/_render/vendor" "$root/build/_render/m"
cp "$root/site/vendor/model-viewer.min.js" "$root/build/_render/vendor/"
[ -f "$out/main/$id-main-preview.glb" ] && cp "$out/main/$id-main-preview.glb" "$root/build/_render/m/p.glb" && \
  echo '[{"id":"p","preview":"m/p.glb","poster":"m/poster.webp"}]' > "$root/build/_render/data/models.json" && \
  python3 "$root/tools/render_posters.py" "$root/build/_render" >/dev/null 2>&1 && cp "$root/build/_render/m/poster.webp" "$out/poster.webp" && echo "poster: $out/poster.webp"
exit $code
