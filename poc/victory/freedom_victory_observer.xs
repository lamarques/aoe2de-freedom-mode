// AoE2DE Freedom Mode - victory observer v0.0.2.
// Read-only local diagnostic, human P1 vs genuine enemy AI P2 offline.
// Startup uses the same P1-in-game check as the validated population mod.
// No gameplay changes, victory declaration, or file writes.
bool freedomModeVictoryObserverV2Ready = false;
int freedomModeVictoryObserverV2Samples = 0;
int freedomModeVictoryObserverV2Players = 0;

rule freedomModeVictoryObserverV2Boot
    active
    minInterval 2
    maxInterval 2
    runImmediately
{
    if (xsGetPlayerInGame(1))
    {
        xsChatData("FMV v0.0.2: observer loaded for P%d", 1);
        freedomModeVictoryObserverV2Players = xsGetNumPlayers();
        xsChatData("FMV v0.0.2: player count = %d", freedomModeVictoryObserverV2Players);
        freedomModeVictoryObserverV2Ready = true;
        xsDisableSelf();
    }
}

rule freedomModeVictoryObserverV2Heartbeat
    active
    minInterval 5
    maxInterval 5
{
    if (freedomModeVictoryObserverV2Ready)
    {
        freedomModeVictoryObserverV2Samples = freedomModeVictoryObserverV2Samples + 1;
        int gameSeconds = xsGetGameTime();
        int mask = 0;
        if (xsGetPlayerInGame(1))
        {
            mask = mask + 1;
        }
        // Only inspect the second slot for the expected two-player test.
        if (freedomModeVictoryObserverV2Players == 2)
        {
            if (xsGetPlayerInGame(2))
            {
                mask = mask + 2;
            }
        }
        xsChatData("FMV v0.0.2: heartbeat = %d", freedomModeVictoryObserverV2Samples);
        xsChatData("FMV v0.0.2: game seconds = %d", gameSeconds);
        xsChatData("FMV v0.0.2: active-player bits = %d", mask);
    }
}
