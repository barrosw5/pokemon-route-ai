:-ensure_loaded("pokemon_list.pl").
:-ensure_loaded("pokemon_info_attacks.pl").
:-ensure_loaded("pokemon_route.pl").

player_starts(0,0).

% Aux Functions

% SearchPokemon in Position (X,Y). Output: (Id, Level).
searchPokemon(M, X, Y, PokemonId) :- route(M), getRow(M, Y, Row), getCol(Row, X, PokemonId).

% Get Row. Output: Row                                
getRow([Row|_], 0, Row).
getRow([_|R],Y, Row) :- Y >0, Y1 is Y-1, getRow(R, Y1, Row).

% Get Col. Output: Col
getCol([Col|_], 0, Col).
getCol([_|C], X, Col):- X >0, X1 is X-1, getCol(C, X1, Col).

% GetId. Output: Id
getPokemonId((Id,_),Id).

% GetLevel. Output: Level
getPokemonLevel((_,Level), Level).

% GetName. Output: name
getPokemonName(Id, Name) :- pokemon(Id, Name, _).

% GetType. Output: [Type] - uma lista
getPokemonType(Id, Type):- pokemon(Id,_,Type).


% TO DO
next_rooms(X,Y,Rooms) :-
    route(M), 
    XUP is X +1,
    XDOWN is X -1,
    YUP is Y+1,
    YDOWN is Y-1,
    % XUP 
    searchPokemon(M,XUP, Y, PokemonIdXUP),
    getPokemonId(PokemonIdXUP, IdXUP),
    getPokemonLevel(PokemonIdXUP, LevelXUP),
    getPokemonName(IdXUP,NameXUP),
    getPokemonType(IdXUP, TypeXUP),
    % XDOWN 
    searchPokemon(M,XDOWN, Y, PokemonIdXDOWN),
    getPokemonId(PokemonIdXDOWN, IdXDOWN),
    getPokemonLevel(PokemonIdXDOWN, LevelXDOWN),
    getPokemonName(IdXDOWN,NameXDOWN),
    getPokemonType(IdXDOWN, TypeXDOWN),
    % YUP
    searchPokemon(M,X, YUP, PokemonIdYUP),
    getPokemonId(PokemonIdYUP, IdYUP),
    getPokemonLevel(PokemonIdYUP, LevelYUP),
    getPokemonName(IdYUP,NameYUP),
    getPokemonType(IdYUP, TypeYUP),
    % YDOWN 
    searchPokemon(M,X, YDOWN, PokemonIdYDOWN),
    getPokemonId(PokemonIdYDOWN, IdYDOWN),
    getPokemonLevel(PokemonIdYDOWN, LevelYDOWN),
    getPokemonName(IdYDOWN,NameYDOWN),
    getPokemonType(IdYDOWN, TypeYDOWN),
    % LIST
    Rooms = [[IdXUP,NameXUP,LevelXUP,XUP, Y, TypeXUP],
    [IdXDOWN,NameXDOWN,LevelXDOWN,XDOWN, Y, TypeXDOWN],
    [IdYUP, NameYUP, LevelYUP, X, YUP, TypeYUP],
    [IdYDOWN,NameYDOWN, LevelYDOWN, X, YDOWN, TypeYDOWN]].