from pathlib import Path

SOURCE = Path("latest_public_source.html")
METAS_PATCH = Path("metas_solutions_public.js")
ROOT = Path("app/ux-intelligence-demo-exact")
TARGET = ROOT / "index.html"

if not SOURCE.exists():
    raise SystemExit("ERROR: falta latest_public_source.html")
if not METAS_PATCH.exists():
    raise SystemExit("ERROR: falta metas_solutions_public.js")

s = SOURCE.read_text(encoding="utf-8")
metas_patch_js = METAS_PATCH.read_text(encoding="utf-8")
required = [
    'data-build="2026-11-18-v6-195-public-synced"',
    'const publicDemoRows=',
    'Metabuscadores',
    'id="uxs-export"',
    'id="uxs-export-cro"',
    'insightRegisterSyncSnapshot'
]
missing = [item for item in required if item not in s]
if missing:
    raise SystemExit("ERROR public source incompleto: " + " | ".join(missing))

if 'ux-demo-readonly-badge' not in s:
    badge = '<span class="ux-demo-readonly-badge">Copia pública · solo consulta</span>'
    s = s.replace(
        '<span class="storage-save-status" id="storage-save-status"',
        badge + '\n        <span class="storage-save-status" id="storage-save-status"',
        1
    )

readonly_css = r'''
<style id="ux-demo-readonly-latest">
.ux-demo-readonly-badge{display:inline-flex;align-items:center;min-height:30px;padding:4px 10px;border:1px solid var(--border-secondary);border-radius:999px;background:#fff;color:var(--text-secondary);font-size:11px;font-weight:700;white-space:nowrap}
#add-document,#add-evidence,#document-upload,#insight-register-upload,
#import-workspace,#import-workspace-input,#import-workspace-confirm,
[data-doc-action="edit"],[data-doc-action="delete"],[data-doc-action="add-register"],
[data-doc-action="link-source"],[data-doc-action="relink-register"],[data-doc-action="replace"],
[data-source-update],[data-confirm-source-update],[data-add-insight-register],
[data-learning-suggestion-confirm],[data-learning-suggestion-edit],[data-learning-suggestion-evidence],
[data-approve-routine-clusters],[data-duplicate-decision],[data-learning-component-edit],
[data-finding-edit],[data-insight-edit],[data-open-publish-preview],[data-confirm-publish],
[data-publish],[data-edit],[data-delete],
#taxonomy .ux-taxonomy-header-actions,.ux-taxonomy-manage-v2,.taxonomy-inline-action,
[data-taxonomy-term-create],#taxonomy-vocabulary-create,[data-vocabulary-add],[data-glossary-create],
.glossary-kebab,[data-glossary-menu],[data-taxonomy-manager-v2],
[data-taxonomy-manager-v2-edit],[data-taxonomy-manager-v2-merge],[data-taxonomy-manager-v2-delete],
[data-taxonomy-edit],[data-taxonomy-delete],[data-propose-taxonomy],
#taxonomy-manager-v2-modal,#taxonomy-manager-v2-edit,#taxonomy-manager-v2-merge,
#taxonomy-manager-v2-confirm,#taxonomy-vocabulary-create-modal,
#taxonomy-manager-v2-edit-action,#taxonomy-manager-v2-merge-action,
#taxonomy-manager-v2-confirm-action,#delete-modal,[data-delete-confirm],
#storage-save-status{display:none!important}
#uxs-export,#uxs-export-cro{display:inline-flex!important}
[data-download-insight-register],[data-doc-download-direct]{display:none!important}
@media(max-width:820px){.ux-demo-readonly-badge{display:none}}
</style>
'''
# ux-public-cro-order-v6197
old_cro_cols = """    const cols=[
      ['Iniciativa','initiative'],['Producto','product'],['Funnel','funnel'],['Minifunnel','minifunnel'],['Componente','component'],
      ['Fecha de incorporación','incorporationDateDisplay'],
      ['Dispositivo','device'],['Tipo de registro','recordType'],['Insight / hallazgo','insight'],['Evidencia','evidence'],
      ['Posible respuesta UX','recommendation'],['Impacto UX','impactUx'],['Tipo de análisis','origin'],['Dimensión','uxLine'],
      ['ID solución UX','solutionId'],['Solución UX propuesta','solutionUx'],['Por qué se plantea','designRationale'],
      ['Estado de la solución','solutionStatus'],['Diseño / referencia','designRef']
    ].map(([label,key])=>({label,key}));"""
new_cro_cols = """    // Orden narrativo aprobado 20-11-2026; aplica a TODAS las descargas CRO.
    const cols=[
      ['Iniciativa','initiative'],
      ['Producto','product'],
      ['Funnel','funnel'],
      ['Minifunnel','minifunnel'],
      ['Componente','component'],
      ['Dispositivo','device'],
      ['Tipo de análisis','origin'],
      ['Tipo de registro','recordType'],
      ['Dimensión','uxLine'],
      ['Insight / hallazgo','insight'],
      ['Evidencia','evidence'],
      ['Impacto UX','impactUx'],
      ['Posible respuesta UX','recommendation'],
      ['Solución UX propuesta','solutionUx'],
      ['Por qué se plantea','designRationale'],
      ['Diseño / referencia','designRef'],
      ['Estado de la solución','solutionStatus'],
      ['ID solución UX','solutionId'],
      ['Fecha de incorporación','incorporationDateDisplay']
    ].map(([label,key])=>({label,key}));"""
if old_cro_cols not in s:
    raise SystemExit("ERROR: no se encuentra el bloque CRO esperado")
s = s.replace(old_cro_cols, new_cro_cols, 1)

if 'id="ux-demo-readonly-latest"' not in s:
    s = s.replace('</head>', readonly_css + '\n</head>', 1)

# ux-public-metas-v6197
metas_script = '<script id="ux-public-metas-solutions-v6197">\n' + metas_patch_js + '\n</script>'
if 'id="ux-public-metas-solutions-v6197"' not in s:
    s = s.replace('</body>', metas_script + '\n</body>', 1)

readonly_js = r'''
<script id="ux-demo-readonly-latest-guard">
(() => {
  document.documentElement.dataset.demoMode='readonly';
  const writeSelectors = [
    '#add-document','#add-evidence','[data-doc-action="edit"]','[data-doc-action="delete"]',
    '[data-doc-action="add-register"]','[data-doc-action="link-source"]','[data-doc-action="relink-register"]',
    '[data-learning-suggestion-confirm]','[data-learning-suggestion-edit]','[data-learning-suggestion-evidence]',
    '[data-learning-component-edit]','[data-approve-routine-clusters]','[data-duplicate-decision]',
    '[data-finding-edit]','[data-insight-edit]','[data-open-publish-preview]','[data-confirm-publish]',
    '[data-taxonomy-term-create]','[data-taxonomy-manager-v2-edit]','[data-taxonomy-manager-v2-merge]',
    '[data-taxonomy-manager-v2-delete]','[data-taxonomy-edit]','[data-taxonomy-delete]',
    '[data-propose-taxonomy]','[data-source-update]','[data-confirm-source-update]',
    '[data-delete-confirm]','[data-download-insight-register]','[data-doc-download-direct]','#import-workspace-confirm','#taxonomy-manager-v2-edit-action',
    '#taxonomy-manager-v2-merge-action','#taxonomy-manager-v2-confirm-action'
  ];
  document.addEventListener('click', e => {
    const target=e.target?.closest?.(writeSelectors.join(','));
    if(!target)return;
    e.preventDefault();
    e.stopImmediatePropagation();
  }, true);
})();
</script>
'''
if 'id="ux-demo-readonly-latest-guard"' not in s:
    s = s.replace('</body>', readonly_js + '\n</body>', 1)

s = s.replace(
    'data-build="2026-11-18-v6-195-public-synced"',
    'data-build="2026-12-04-v6-198-public-248"',
    1
)
if 'data-build="2026-12-04-v6-198-public-248"' not in s:
    raise SystemExit("ERROR: no se ha actualizado el build público")
if 'ux-public-metas-solutions-v6197' not in s or 'UX-META-005' not in s:
    raise SystemExit("ERROR: no se ha inyectado la capa Metabuscadores/Figma")
if any(token not in s for token in ['UX-META-006','UX-META-007','UX-META-008','IR-1795431300000-IR-3']):
    raise SystemExit("ERROR: faltan los 3 hallazgos nuevos de Metabuscadores")

ROOT.mkdir(parents=True, exist_ok=True)
TARGET.write_text(s, encoding="utf-8")
print("UX Intelligence public snapshot installed")
print("v6-198 · 248 registros · 46 documentos · 44 Metabuscadores · read-only · consulta completa + exportaciones Explorar")