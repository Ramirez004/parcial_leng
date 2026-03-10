%{
#include <stdio.h>

extern int yylex();
void yyerror(const char *s);

double newton(double n);
%}

%union {
    double val;
}

%token <val> NUMBER
%token END

%%

input:
      NUMBER END {
            double r = newton($1);
            printf("Raiz cuadrada: %f\n", r);
      }
;

%%

void yyerror(const char *s){
    printf("Error: %s\n", s);
}

int main(){
    yyparse();
    return 0;
}
