
% Types de crimes

crime_type(assassinat).
crime_type(vol).
crime_type(escroquerie).


% Faits

suspect(john).
suspect(mary).
suspect(alice).
suspect(bruno).
suspect(sophie).

has_motive(john, vol).
was_near_crime_scene(john, vol).
has_fingerprint_on_weapon(john, vol).

has_motive(mary, assassinat).
was_near_crime_scene(mary, assassinat).
has_fingerprint_on_weapon(mary, assassinat).

has_motive(alice, escroquerie).
has_bank_transaction(alice, escroquerie).

has_bank_transaction(bruno, escroquerie).

owns_fake_identity(sophie, escroquerie).
eyewitness_identification(sophie, assassinat).


% Règles 

is_guilty(Suspect, vol) :-
    has_motive(Suspect, vol),
    was_near_crime_scene(Suspect, vol),
    has_fingerprint_on_weapon(Suspect, vol).

is_guilty(Suspect, assassinat) :-
    has_motive(Suspect, assassinat),
    was_near_crime_scene(Suspect, assassinat),
    ( has_fingerprint_on_weapon(Suspect, assassinat)
    ; eyewitness_identification(Suspect, assassinat)
    ).

is_guilty(Suspect, escroquerie) :-
    ( has_motive(Suspect, escroquerie)
    ; has_bank_transaction(Suspect, escroquerie)
    ; owns_fake_identity(Suspect, escroquerie)
    ).

% Règle pour l'interface : liste tous les suspects coupables d'un crime
guilty_suspects(CrimeType, Suspect) :-
    is_guilty(Suspect, CrimeType),
    suspect(Suspect).


% Entrée principlale

main :-
    writeln(' System d\'enquete policier'),
    writeln('Suspects disponibles:'),
    forall(suspect(S), (write(' - '), writeln(S))),
    nl,
    writeln('Types de crimes:'),
    forall(crime_type(C), (write(' - '), writeln(C))),
    nl,
    write('Entrez le suspect (ex: john).: '),
    read(Suspect),
    write('Entrez le type de crime (ex: vol).: '),
    read(Crime),
    (   is_guilty(Suspect, Crime)
    ->  writeln('Ce suspect est coupable')
    ;   writeln('Ce suspect n\'est pas coupable')
    ),
    halt.