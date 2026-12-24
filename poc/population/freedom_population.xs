// AoE2DE Freedom Mode — population proof of concept.
// Original MIT-licensed fragment, appended to a LOCAL copy of Effects.xs.
// Test ONLY in a fresh offline skirmish with the human in player slot 1.
// Resource 32 is documented by the community as Bonus Population Cap.
// No manipulation of population headroom, unit costs, or AI.
rule freedomModePopulationProbe
    active
    minInterval 2
    maxInterval 2
    runImmediately
{
    if (xsGetPlayerInGame(1))
    {
        float oldBonus = xsPlayerAttribute(1, 32);
        // A floor guard prevents repeated grants if several XS instances
        // reach this rule or if a saved session initializes it again.
        // Add rather than replace, to preserve an ordinary existing bonus.
        if (oldBonus >= 0.0 && oldBonus < 500.0)
        {
            xsSetPlayerAttribute(1, 32, oldBonus + 500.0);
            xsChatData("Freedom Mode POC: population bonus applied to P%d", 1);
        }
        xsDisableSelf();
    }
}
