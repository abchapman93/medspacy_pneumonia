# medspaCy Pneumonia NLP - Updated Setup Instructions

## Overview

The pneumonia NLP pipeline has been updated to use **medspaCy 1.3.1** (from the `alec_context_refactor` branch), which includes performance improvements to the ConText component. This replaces the previous dependency on medspaCy 0.2.0.0.

**Branch:** `update-medspacy-1.3`

## Requirements

- Python 3.11
- conda (recommended) or pip + venv
- Git

## Setup

### Option A: conda (recommended)

```bash
git clone https://github.com/abchapman93/medspacy_pneumonia.git
cd medspacy_pneumonia
git checkout update-medspacy-1.3

conda env create -f environment.yml
conda activate pna-medspacy
pip install -e .
python -m spacy download en_core_web_sm
```

### Option B: pip + venv

```bash
git clone https://github.com/abchapman93/medspacy_pneumonia.git
cd medspacy_pneumonia
git checkout update-medspacy-1.3

python3.11 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m spacy download en_core_web_sm
```

## Verify Installation

```bash
# Run tests
python -m pytest tests/ -v

# Quick smoke test
python -c "
from medspacy_pna import build_nlp
nlp = build_nlp('emergency')
doc = nlp('A/P: The patient has pneumonia.')
for ent in doc.ents:
    print(f'{ent.text}: negated={ent._.is_negated}, section={ent._.section_category}')
print(f'Classification: {doc._.document_classification}')
"
```

Expected output:
```
pneumonia: negated=False, section=observation_and_plan
Classification: POS
```

## What Changed

### Dependencies
- Python: 3.8 -> 3.11
- medspaCy: 0.2.0.0 -> 1.3.1 (from `alec_context_refactor` branch)
- spaCy: 3.1.x -> 3.7.x
- Sentence segmentation: spaCy parser -> PyRuSH

### API Changes (if you have custom code)
If you have code that extends or uses the pipeline directly, note these breaking changes in medspaCy 1.3:

- `ConTextComponent` renamed to `ConText`
- `ConTextModifier.span` removed; use `modifier.modifier_span` (returns `(start, end)` token indices, not a spaCy Span)
- `PreprocessingRule` now takes string patterns, not compiled regex objects
- `PostprocessingPattern`: use keyword args instead of `condition_args`
- `PostprocessingRule`: use keyword args instead of `action_args`
- `Sectionizer`: `add_attrs` parameter renamed to `span_attrs`

## Known Issues

- Section titles that rely on trailing newlines (e.g., `\nAssessment & Plan\n`) may not be detected because the preprocessor strips whitespace before the sectionizer runs. This affects a small number of edge cases and does not impact real clinical notes (which have more surrounding text).
- The `match_target_sents_only` optimization in medspaCy 1.3.1 has a bug with multi-sentence documents. It is disabled in this pipeline as a workaround.

## Questions?

Contact Alec Chapman (alec.chapman@hsc.utah.edu).
