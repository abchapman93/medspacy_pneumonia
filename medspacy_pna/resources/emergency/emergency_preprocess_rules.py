from medspacy.preprocess import PreprocessingRule
import re

preprocess_rules = [
    PreprocessingRule(r"(\*\s|--){2,}[\s]*[\n\r]",
                      repl=":\n",
                      desc="Sometimes asterisks/dashes are used to indiciate section headers, replace with colons and a newline"),
    PreprocessingRule(r" \* \* \* \*_______[\n\r]",
                      repl=":\n",
                      desc="Sometimes asterisks/dashes are used to indiciate section headers, replace with colons and a newline"),
    PreprocessingRule(r"[\s ]*\*[\s ]*[\n\r][\s ]*[*]{4,}",
                      repl=":\n",
                      desc="Sometimes blocks of asterisks are used to indiciate section headers, replace with colons and a newline"),
    PreprocessingRule(r"\n\nADDENDUM:\n\n", repl="\n\n<<ADDENDUM>>:\n\n",
                      desc="Appended addenda need to be clearer"),
]