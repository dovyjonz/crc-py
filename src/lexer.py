import ply.lex as lex


class RequisiteLexer(object):
    tokens = (
        'WHITESPACE',

        'CONJUNCTION',
        'DISJUNCTION',
        'ADJOIN',

        'PAREN_OPEN',
        'PAREN_CLOSE',

        'SUBJECT',
        'RANGE_START',
        'RANGE_END',

        'COURSE_NUMBER',
        'COURSE_SUBJECT',
    )
    # t_WHITESPACE = r'\s+'

    # t_SUBJECT = r'Subject'
    # t_RANGE_START = r'BETWEEN'
    # t_RANGE_END = r'and'

    def t_WHITESPACE(self, t):
        r'\s+'
        pass

    def t_SUBJECT(self, t):
        r'Subject'
        pass

    def t_RANGE_START(self, t):
        r'BETWEEN\s+[0-9]{3}'
        range_start = int(t.value.split(" ")[-1].strip())
        t.value = range_start
        return t

    def t_RANGE_END(self, t):
        r'and\s+[0-9]{3}'
        range_end = int(t.value.split(" ")[-1].strip())
        t.value = range_end
        return t

    # t_CONJUNCTION = r'AND'

    def t_CONJUNCTION(self, t):
        r'AND'
        return t

    t_DISJUNCTION = r'OR'
    t_ADJOIN = r'/'

    t_PAREN_OPEN = r'\('
    t_PAREN_CLOSE = r'\)'

    t_COURSE_NUMBER = r'\d{3}[\w\.]?'
    t_COURSE_SUBJECT = r'([A-Z]{3,4})|("[A-Z]{3,4}")'

    def t_error(self, t):
        print("Illegal character '%s'" % t.value[0])
        t.lexer.skip(1)

    def build(self, **kwargs):
        self.lexer = lex.lex(module=self, **kwargs)

    def tokenize(self, requisites: str):
        self.lexer.input(requisites)
        # tok = self.lexer.token()

        for token in self.lexer:
            yield token

# lexer = RequisiteLexer()
# lexer.build()
# for token in lexer.tokenize('MATH 162 AND PHYS 162 AND ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'):
#     print(token)
