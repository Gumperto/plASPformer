% Encoding
walkable(X,Y) :- empty(X,Y), solid(X,@below(Y)).

% Instance
solid(0,1).
empty(0,0).
