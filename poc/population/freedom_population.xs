// AoE2DE Freedom Mode — population proof of concept v0.0.2.
// Original MIT-licensed fragment appended to a LOCAL copy of Effects.xs.
// Fresh offline skirmish, human in player slot 1. Resource 32 = Bonus Population Cap.
// No manipulation of population headroom, unit costs, or AI.
bool freedomModePopulationProbeV2Ready = false;

rule freedomModePopulationProbeV2
    active
    minInterval 2
    maxInterval 2
    runImmediately
{
    if (xsGetPlayerInGame(1))
    {
        xsChatData("FM v0.0.2: rule active for P%d", 1);
        float oldBonus = xsPlayerAttribute(1, 32);
        int before = oldBonus;
        xsChatData("FM v0.0.2: bonus before = %d", before);
        // Floor guard prevents another grant after the target bonus has
        // already been reached. This is not a save/load-safe final design.
        if (oldBonus >= 0.0 && oldBonus < 500.0)
        {
            // Use the engine's resource-effect path instead of a raw write.
            // Explicit target player is supported in build 185872 and later.
            xsEffectAmount(cModResource, 32, cAttributeAdd, 500.0, 1);
        }
        int after = xsPlayerAttribute(1, 32);
        xsChatData("FM v0.0.2: bonus after = %d", after);
        freedomModePopulationProbeV2Ready = true;
        xsDisableSelf();
    }
}

rule freedomModePopulationProbeV2Verify
    active
    minInterval 10
    maxInterval 10
{
    if (freedomModePopulationProbeV2Ready && xsGetPlayerInGame(1))
    {
        int persisted = xsPlayerAttribute(1, 32);
        xsChatData("FM v0.0.2: delayed bonus = %d", persisted);
        xsDisableSelf();
    }
}
