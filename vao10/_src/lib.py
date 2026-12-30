def P(kind, title, ins, items, passage=None):
    return dict(kind=kind, title=title, ins=ins, items=items, passage=passage)

def G(items): return P('mc', 'Grammar and vocabulary', 'Choose the best option (A, B, C or D) to complete each sentence.', items)
def WF(items): return P('mc', 'Word forms', 'Choose the correct form of the word to complete each sentence.', items)
def COMM(items): return P('mc', 'Communication', 'Choose the best response to complete each exchange.', items)
def TR(items): return P('mc', 'Sentence transformation', 'Choose the sentence that is closest in meaning to the given one.', items)
def CB(items): return P('mc', 'Sentence combination', 'Choose the sentence that best combines each pair of sentences.', items)
def RO(items, dialog=None):
    return P('ro', 'Arrangement', 'Choose the best order of the lines/sentences to make a natural conversation, a meaningful paragraph or a letter.', items)
def CLOZE(passage, items, title='Cloze text'):
    return P('cloze', title, 'Read the passage and choose the word or phrase that best fits each numbered blank.', items, passage)
def TEXTC(passage, items):
    return P('cloze', 'Text completion', 'Read the passage and choose the sentence that best fits each numbered blank.', items, passage)
def READ(passage, items, title='Reading comprehension'):
    return P('mc', title, 'Read the passage and choose the correct answer to each question.', items, passage)
def SYN(items): return P('mc', 'Synonyms and antonyms', 'Choose the word or phrase CLOSEST or OPPOSITE in meaning to the underlined part, as shown in each question.', items)
def ERR(items): return P('err', 'Error identification', 'Choose the underlined part (A, B, C or D) that needs correcting.', items)
def SIGN(items): return P('sign', 'Signs and notices', 'Read each notice and choose the correct answer.', items)
