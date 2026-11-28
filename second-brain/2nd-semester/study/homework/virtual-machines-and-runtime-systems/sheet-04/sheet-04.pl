% Exercise Sheet 4, Problem 1 (a)-(c) — Prolog, entitled before (d).
% Numerals: z, s(z), s(s(z)), ...   Lists: nil, cons(H,T)  ==  [] and [H|T]
% Load in the CIP pool:  /home/groessli/bin/swipl   then   [sheet-04].
% Not run here: no swipl/prolog on this host.

% (a) leq(A,B): A <= B.   Clause 1 binds nothing, so leq also generates.
leq(z, _).
leq(s(A), s(B)) :- leq(A, B).

% (b) allleq(A,L): every element of L is >= A.  Empty list: vacuously true.
allleq(_, nil).
allleq(A, cons(B, L)) :- leq(A, B), allleq(A, L).

% (c) sorted(L): ascending (non-decreasing) order.
sorted(nil).
sorted(cons(_, nil)).
sorted(cons(A, cons(B, L))) :- leq(A, B), sorted(cons(B, L)).

% --- queries from the sheet ------------------------------------------------
% ?- sorted(cons(z,cons(s(z),cons(s(s(s(z))),nil)))).      % true
% ?- sorted(cons(z,cons(X,cons(s(s(s(z))),nil)))).          % X = z ; s(z) ; s(s(z)) ; s(s(s(z)).
