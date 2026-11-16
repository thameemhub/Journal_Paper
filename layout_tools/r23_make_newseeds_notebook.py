"""Round 23: build Model_CODE/Model_newseeds_DRAFT.ipynb from Model_CODE/Model.ipynb (unchanged original).
Same model, data, hyper-parameters and evaluation as the paper's runs. Changes only:
  - SEEDS = [3..9] (new support draws; seeds 0-2 already exist in Output_Result)
  - variants run: V0_TFA_cos and V4_Extreme_RCNN only
  - Experiment A (full-data) skipped
  - base teacher loaded from B0_base_teacher.pth if attached under /kaggle/input (the checkpoint used for seeds 0-2),
    otherwise retrained exactly as before; the source is recorded in run_manifest.json
  - outputs cleared; run_manifest.json written next to the CSVs."""
import copy, json, os

ROOT = r'C:\Journal_Paper'
SRC = os.path.join(ROOT, r'Model_CODE\Model.ipynb')
DST = os.path.join(ROOT, r'Model_CODE\Model_newseeds_DRAFT.ipynb')
assert not os.path.exists(DST), 'exists'
nb = json.load(open(SRC, encoding='utf-8'))
cells = nb['cells']
src = lambda i: ''.join(cells[i]['source'])


def setsrc(i, s):
    cells[i]['source'] = s.splitlines(keepends=True)


def sub(i, old, new):
    s = src(i)
    assert s.count(old) == 1, (i, old)
    setsrc(i, s.replace(old, new))


ind = lambda s, n=4: ''.join((' ' * n + l) if l.strip() else l for l in s.splitlines(keepends=True))

# 1) config
sub(1, 'SEEDS         = [0, 1, 2]        # few-shot seeds (each seed samples a different K-shot support set)',
    'SEEDS         = [3, 4, 5, 6, 7, 8, 9]   # NEW support draws (seeds 0-2 were run before, results in Output_Result)\n'
    'RUN_VARIANTS  = ["V0_TFA_cos", "V4_Extreme_RCNN"]   # TFA baseline and full Extreme R-CNN only\n'
    'RUN_FULL_DATA = False            # Experiment A (full-data upper bound) already exists; skip it\n'
    'TEACHER_PATH  = None             # None = use B0_base_teacher.pth if attached under /kaggle/input, else retrain')

# 8) Experiment A: keep val_fn_all (used by the few-shot runner), skip training
s = src(11)
vf = 'def val_fn_all(m):\n    return evaluate_preds(val_recs, val_gt, predict(m, val_loader), conf=0.5)[0]\n'
assert s.count(vf) == 1
rest = s.replace(vf, '')
head, body = rest.split('\n', 1)
setsrc(11, head + '\n' + vf + '\nif RUN_FULL_DATA:\n' + ind(body) + '\nelse:\n    print("Experiment A skipped (RUN_FULL_DATA = False)")\n')

# 9) base teacher: load the paper's checkpoint if attached
s = src(13)
cut = 'set_seed(SEED_FULL)\nmodel_base'
assert s.count(cut) == 1
pre, post = s.split(cut, 1)
setsrc(13, pre +
       '_tp = TEACHER_PATH or next(iter(sorted(glob.glob("/kaggle/input/**/B0_base_teacher.pth", recursive=True))), None)\n'
       'if _tp:\n'
       '    BASE_STATE = torch.load(_tp, map_location="cpu")\n'
       '    TEACHER_SOURCE = "loaded " + _tp\n'
       '    print("Base teacher loaded from", _tp, "(same checkpoint as seeds 0-2)")\n'
       'else:\n' + ind(cut + post).rstrip('\n') + '\n' +
       '    TEACHER_SOURCE = "retrained in this notebook (seed %d)" % SEED_FULL\n')

# 12) run only the chosen variants
sub(17, '        for vk in VARIANTS:', '        for vk in RUN_VARIANTS:')

# 14) plots must not stop the run
setsrc(19, 'try:\n' + ind(src(19)) + '\nexcept Exception as e:\n    print("plotting skipped:", e)\n')

# 15) manifest before packaging
setsrc(20, 'import platform\n'
           'json.dump(dict(seeds=SEEDS, variants=RUN_VARIANTS, K=K_LIST, teacher=TEACHER_SOURCE,\n'
           '               lam_hint=LAMBDA_HINT, lam_tri=LAMBDA_TRI, margin=TRI_MARGIN, fs_epochs=FS_EPOCHS,\n'
           '               torch=torch.__version__, torchvision=torchvision.__version__,\n'
           '               gpu=torch.cuda.get_device_name(0) if DEV.type == "cuda" else "cpu",\n'
           '               finished=time.strftime("%Y-%m-%d %H:%M:%S")),\n'
           '          open(os.path.join(OUT_DIR, "run_manifest.json"), "w"), indent=1)\n' + src(20))

# title note
cells.insert(0, {'cell_type': 'markdown', 'metadata': {}, 'source': [
    '# NEW SEEDS RUN (round 23, DRAFT)\n', '\n',
    'Copy of `Model.ipynb` with only these changes: seeds 3-9, variants V0 (TFA) and V4 (Extreme R-CNN), '
    'Experiment A skipped, base teacher loaded from `B0_base_teacher.pth` when attached. '
    'Everything else (data, model, hyper-parameters, evaluation) is identical.\n', '\n',
    '**Kaggle setup:** GPU T4 x1 or P100; Internet ON; add the same Roboflow COCO dataset as before; '
    'add a dataset containing `B0_base_teacher.pth`. Run All. Download `bottle_defect_results.zip` from the Output tab.\n']})
for c in cells:
    if c['cell_type'] == 'code':
        c['outputs'] = []; c['execution_count'] = None
nb['metadata'] = {k: v for k, v in nb['metadata'].items() if k in ('kernelspec', 'language_info', 'kaggle')}
json.dump(nb, open(DST, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('written', DST, os.path.getsize(DST), 'bytes')
