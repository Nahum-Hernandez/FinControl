
% FINCONTROL - PROGRAMACION LOGICA

% Sin ingresos ni gastos
situacion(I, G, sin_datos) :-
    I =:= 0,
    G =:= 0.

% Hay gastos pero no ingresos
situacion(I, G, sin_ingresos) :-
    I =:= 0,
    G > 0.

% Los gastos superan los ingresos
situacion(I, G, alerta) :-
    I > 0,
    G > I.

% Se ha gastado entre el 80% y el 100%
situacion(I, G, advertencia) :-
    I > 0,
    G >= I * 0.8,
    G =< I.

% Los gastos son menores al 80%
situacion(I, G, estable) :-
    I > 0,
    G >= 0,
    G < I * 0.8.
