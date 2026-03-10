%{
#include "raiz.tab.h"
#include <stdlib.h>
%}

%%

[0-9]+(\.[0-9]+)?   {yylval.val = atof(yytext);; return NUMBER; }
\n                  return END;
[ \t]               ;
.                   ;

%%

int yywrap() {
    return 1;
}
