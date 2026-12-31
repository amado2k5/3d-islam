# 3d.islam.museum

Printable 3D models of Islamic heritage from islam.museum and the community.

- `site/`: static gallery (no build step). The catalogue is `site/data/models.json`. Test with `python3 tests/test_site.py site`.
- `tools/`: `validate_mesh.py` and `intake.sh` (checks for incoming Meshy files), `fallback_masjid_al_haram.py` (parametric model), `render_posters.py`, `harvest_commons.py` (reference photos).
- `research/`: prompts, reference photos with licensing, printer and pricing research.
- `docs/`: Meshy runbook, deployment guide.
- `PROGRESS.md`: progress log and blockers.

Printable STL/3MF files are git-ignored and never published without the owner's approval.
