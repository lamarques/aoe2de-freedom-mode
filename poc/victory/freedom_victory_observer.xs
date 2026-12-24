// AoE2DE Freedom Mode - victory lifecycle diagnostic v0.0.1.
// Original MIT-licensed, read-only observer. Offline standard 1v1:
// human player 1 versus genuine enemy AI player 2.
// No population, AI, victory conditions, player state, or orders are changed.
// The rule reports only its own counters, engine time/turn, and status bits.
bool freedomModeVictoryObserverStarted = false;
int freedomModeVictoryObserverPoll = 0;
int freedomModeVictoryObserverLastLog = -30;
int freedomModeVictoryObserverLastMask = 3;
int freedomModeVictoryObserverEndSamples = 0;

rule freedomModeVictoryObserver
    active
    minInterval 1
    maxInterval 1
    runImmediately
{
    if (!freedomModeVictoryObserverStarted)
    {
        int playerCount = xsGetNumPlayers();
        // Wait for game initialization. Do not inspect absent player slots.
        if (playerCount == 2)
        {
            if (xsGetPlayerInGame(1) && xsGetPlayerInGame(2))
            {
                freedomModeVictoryObserverStarted = true;
                xsChatData("FMV v0.0.1: observer started; players = %d", playerCount);
            }
        }
        else if (playerCount > 0)
        {
            xsChatData("FMV v0.0.1: requires 2 players; found = %d", playerCount);
            xsDisableSelf();
        }
    }

    if (freedomModeVictoryObserverStarted)
    {
        freedomModeVictoryObserverPoll = freedomModeVictoryObserverPoll + 1;
        int mask = 0;
        if (xsGetPlayerInGame(1))
        {
            mask = mask + 1;
        }
        if (xsGetPlayerInGame(2))
        {
            mask = mask + 2;
        }

        bool changed = (mask != freedomModeVictoryObserverLastMask);
        int interval = 30;
        if (mask != 3)
        {
            interval = 5;
        }
        // Use observer invocations rather than elapsed time for the
        // heartbeat. If callbacks continue while the engine time is frozen,
        // a repeated time/turn can be distinguished from a working simulation.
        if (changed || freedomModeVictoryObserverPoll - freedomModeVictoryObserverLastLog >= interval)
        {
            if (changed)
            {
                xsChatData("FMV v0.0.1: status changed; bits = %d", mask);
            }
            int gameSeconds = xsGetGameTime();
            int gameTurn = xsGetTurn();
            xsChatData("FMV v0.0.1: observer sample = %d", freedomModeVictoryObserverPoll);
            xsChatData("FMV v0.0.1: game seconds = %d", gameSeconds);
            xsChatData("FMV v0.0.1: engine turn = %d", gameTurn);
            xsChatData("FMV v0.0.1: active-player bits = %d", mask);
            freedomModeVictoryObserverLastLog = freedomModeVictoryObserverPoll;
            freedomModeVictoryObserverLastMask = mask;

            // Bound the burst after a status change; normal gameplay and
            // engine victory processing are unaffected.
            if (mask != 3)
            {
                freedomModeVictoryObserverEndSamples = freedomModeVictoryObserverEndSamples + 1;
                if (freedomModeVictoryObserverEndSamples >= 12)
                {
                    xsChatData("FMV v0.0.1: observer finished; samples = %d", freedomModeVictoryObserverEndSamples);
                    xsDisableSelf();
                }
            }
        }
    }
}
