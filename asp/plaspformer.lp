% Zero indexed
#const width = @get_width().
#const height = @get_height().

% Instance
start(@get_start_x(), @get_start_y()).
goal(@get_goal_x(), @get_goal_y()).

#program base.
cell(0..width-1,0..height-1).

% Choice rule for solid, the not chosen stuff is empty. Backtrack when step fails
{ solid(X,Y) } :- cell(X,Y).
empty(X,Y) :- cell(X,Y), not solid(X,Y).

% Start must be empty and the block below must be solid
on(X,Y,0) :- start(X,Y).
:- start(X,Y), not empty(X,Y).
:- start(X,Y), not solid(X,Y+1).

#program step(t).
% Forward 1
reachable(X,Y,t) :- empty(X,Y), solid(X,Y+1), on(X-1,Y,t-1).
reachable(X,Y,t) :- goal(X,Y), on(X-1,Y,t-1).

% Up 1
reachable(X,Y,t) :- empty(X,Y), solid(X,Y+1), on(X,Y+1,t-1).
reachable(X,Y,t) :- goal(X,Y), on(X,Y+1,t-1).

% Up-forward 1 each
reachable(X,Y,t) :- empty(X,Y), solid(X,Y+1), not solid(X-1,Y), on(X-1,Y+1,t-1).
reachable(X,Y,t) :- goal(X,Y), not solid(X-1,Y), on(X-1,Y+1,t-1).

% Choose one tile to be on
1 { on(X,Y,t) : reachable(X,Y,t) } 1.

#program check(t).
#external query(t).
:- query(t), goal(X,Y), not on(X,Y,t).

#show solid/2.
#show empty/2.
#show start/2.
#show goal/2.
