"""Check the compact management report: page cap, no printed history and no signatures."""
import copy
import json
from pypdf import PdfReader


def run_checks(example, root, checks, build, rejected_with):
    assets = example.parent
    source = json.loads((assets/'ejemplo-informe-gerencial.json').read_text(encoding='utf-8'))
    result, pdf = build('informe-gerencial', source)
    assert result['pages'] <= 3
    text = ' '.join((p.extract_text() or '') for p in PdfReader(pdf).pages)
    # The history stays in the manifest and is not printed unless asked for.
    assert 'Histórico de revisiones' not in text
    assert 'Firmas' not in text
    assert 'Estado actual' in text and 'Próximos pasos' in text
    checks.append({'case': 'informe-gerencial-sin-historial-ni-firmas', 'pages': result['pages']})

    # Past the cap the engine fails and does not shrink the text.
    value = copy.deepcopy(source)
    filler = ' '.join(['Texto de relleno para superar el tope de páginas del informe gerencial.'] * 40)
    for _ in range(6):
        value['sections'][1]['blocks'].append({'type': 'paragraph', 'text': filler})
    rejected_with('informe-gerencial-excede-el-tope', value, 'el máximo es 3')

    value = copy.deepcopy(source)
    value['document']['show_changes'] = True
    shown, shown_pdf = build('informe-gerencial-historial', value)
    printed = ' '.join((p.extract_text() or '') for p in PdfReader(shown_pdf).pages)
    assert 'Histórico de revisiones' in printed
    checks.append({'case': 'informe-gerencial-historial-opcional'})
