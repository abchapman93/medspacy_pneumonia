from medspacy.postprocess import postprocessing_functions
from medspacy.postprocess import PostprocessingPattern, PostprocessingRule
from ...constants import PNEUMONIA_CONCEPTS, FINDINGS_CONCEPTS, TARGET_CONCEPTS
from ..common.common_postprocess_rules import set_ignored


def set_historical(ent, i, input_span_type=None, span_group_name=None, value=True):
    ent._.is_historical = value

postprocess_rules = [
    PostprocessingRule(
        patterns=[
            PostprocessingPattern(lambda ent: ent.label_ in TARGET_CONCEPTS),
            PostprocessingPattern(lambda ent: ent._.section_category in ("history_of_present_illness", "admission_diagnoses")),
        ],
        action=set_historical, value=True,
        description="If a mention of pneumonia occurs in the HPI in a discharge summary, "
    ),
    PostprocessingRule(
        patterns=[
            PostprocessingPattern(lambda ent: ent.label_ in TARGET_CONCEPTS),
            PostprocessingPattern(postprocessing_functions.is_modified_by_category, category="IGNORE"),
        ],
        action=set_ignored, value=True,
        description="In the D/C summary, ignore mentions of 'rule out pneumonia' "
    ),

    # TODO: will need to revisit this to make it more specific
    # PostprocessingRule(
    #     patterns=[
    #         PostprocessingPattern(lambda ent: ent.label_ in FINDINGS_CONCEPTS),
    #         PostprocessingPattern(lambda ent: ent._.section_category
    #                                           not in ("observation_and_plan", "discharge_diagnoses")),
    #     ],
    #     action=postprocessing_functions.set_uncertain,
    #     action_args=(True,),
    #     description="Only count findings like consolidation in a discharge summary if they are included"
    #                 " in a section like assessment/plan or discharge diagnoses "
    #                 "to avoid using evidence from radiology reports"
    # ),
]