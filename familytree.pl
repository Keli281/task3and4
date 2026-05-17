% Task Three - Family Tree Prolog Program

% Facts - Family Relationships
parent(john, mary).
parent(john, peter).
parent(susan, mary).
parent(susan, peter).
parent(mary, alice).
parent(mary, bob).
parent(peter, charlie).
parent(peter, diana).
parent(alice, emma).
parent(bob, frank).

% Gender facts (for aunt/uncle logic)
male(john).
male(peter).
male(bob).
male(charlie).
male(frank).

female(susan).
female(mary).
female(alice).
female(diana).
female(emma).

% Rules - Relationships

% Grandparent
grandparent(X, Y) :- parent(X, Z), parent(Z, Y).

% Parent (already have facts, but adding rule for clarity)
% parent(X, Y) already defined above

% Child (reverse of parent)
child(X, Y) :- parent(Y, X).

% Grandchild
grandchild(X, Y) :- grandparent(Y, X).

% Sibling (share at least one parent)
sibling(X, Y) :- parent(Z, X), parent(Z, Y), X \= Y.

% Brother
brother(X, Y) :- sibling(X, Y), male(X).

% Sister
sister(X, Y) :- sibling(X, Y), female(X).

% Uncle (brother of parent)
uncle(X, Y) :- brother(X, Z), parent(Z, Y).

% Aunt (sister of parent)
aunt(X, Y) :- sister(X, Z), parent(Z, Y).

% Cousin (child of aunt/uncle)
cousin(X, Y) :- parent(Z, X), sibling(Z, W), parent(W, Y), X \= Y.

% Display all grandchildren of John
display_grandchildren :-
    write('Grandchildren of John:'), nl,
    grandparent(john, X),
    write(X), nl,
    fail.
display_grandchildren.

% Display all aunts/uncles of Alice
display_aunts_uncles :-
    write('Aunts and Uncles of Alice:'), nl,
    ( aunt(X, alice); uncle(X, alice) ),
    write(X), nl,
    fail.
display_aunts_uncles.

% Main query to run all
run :-
    write('=== FAMILY TREE QUERIES ==='), nl, nl,
    display_grandchildren, nl,
    display_aunts_uncles, nl,
    write('All siblings:'), nl,
    sibling(X, Y),
    write(X), write(' is sibling of '), write(Y), nl,
    fail.
run.