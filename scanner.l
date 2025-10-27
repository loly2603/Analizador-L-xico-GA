%{
#include <stdio.h>
int yywrap() { return 1; }
%}

%%


"int"|"float"|"char"         { printf("TOKEN: palabra clave '%s'\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]*        { printf("TOKEN: identificador '%s'\n", yytext); }

[0-9]+                        { printf("TOKEN: número '%s'\n", yytext); }

[0-9]+"."[0-9]+              { printf("TOKEN desconocido: '%s'\n", yytext); }

"="|"+"|"-"|"*"|"/"          { printf("TOKEN: operador '%s'\n", yytext); }

";"                          { printf("TOKEN: símbolo '%s'\n", yytext); }
"("                          { printf("TOKEN: símbolo '%s'\n", yytext); }
")"                          { printf("TOKEN: símbolo '%s'\n", yytext); }

\".*\"                      { printf("TOKEN desconocido: '%s'\n", yytext); }

\'.\'                       { printf("TOKEN desconocido: '%s'\n", yytext); }

"//".*                      { /* ignorar comentarios */ }

[ \t\r\n]+                  { /* ignorar espacios */ }

.                           { printf("TOKEN desconocido: '%s'\n", yytext); }


%%

int main() {
    yylex();
    return 0;
}