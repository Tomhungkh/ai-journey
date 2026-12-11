from classify import classify
from classify_inputs import CASES
from evaluate import evaluate

evaluate("classify",
          CASES, 
          lambda c: classify(c[0]).label, 
          lambda got, c: got == c[1])
