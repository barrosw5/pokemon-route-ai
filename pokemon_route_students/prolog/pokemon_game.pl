:-ensure_loaded("pokemon_list.pl").
:-ensure_loaded("pokemon_info_attacks.pl").
:-ensure_loaded("pokemon_route.pl").

player_starts(0,0).

% Aux Functions

% SearchPokemon in Position (X,Y). Output: (Id, Level).
searchPokemon(M, X, Y, PokemonData) :- route(M), getRow(M, Y, Row), getCol(Row, X, PokemonData).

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

% getPokemonData
getPokemonData(M, NX, NY, [Id, Name, Level, NX, NY, Types]) :-
    NX >= 0, NX =< 4,
    NY >= 0, NY =< 4,
    searchPokemon(M, NX, NY, PokemonData),
    getPokemonId(PokemonData, Id),
    getPokemonLevel(PokemonData, Level),
    getPokemonName(Id, Name),
    getPokemonType(Id, Types).


% TO DO
next_rooms(X, Y, Rooms) :-
    route(M),
    findall(
        RoomInfo,
        (
            (NX is X + 1, NY is Y ;
             NX is X - 1, NY is Y ;
             NX is X,     NY is Y + 1 ;
             NX is X,     NY is Y - 1),
            getPokemonData(M, NX, NY, RoomInfo)
        ),
        Rooms
    ).