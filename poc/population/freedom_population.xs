// AoE2DE Freedom Mode — expanded population POC v0.0.3.
// Original MIT-licensed fragment appended to a LOCAL copy of Effects.xs.
// Fresh offline skirmish, human in player slot 1.
// v0.0.2 demonstrated resource 32 = 25 -> 525 and HUD = 525/525
// on build 188329. This version scales the same engine effect to +10,000.
// Housing, unit population costs, and AI remain unchanged.
bool freedomModePopulationProbeV3Ready = false;

rule freedomModePopulationProbeV3
    active
    minInterval 2
    maxInterval 2
    runImmediately
{
    if (xsGetPlayerInGame(1))
    {
        float oldCap = xsPlayerAttribute(1, 32);
        // Wait until the engine has initialized a positive ceiling.
        if (oldCap > 0.0)
        {
            int before = oldCap;
            xsChatData("FM v0.0.3: active for P%d", 1);
            xsChatData("FM v0.0.3: cap before = %d", before);
            // Vanilla skirmish caps are below 10,000. A cap at or above
            // this threshold is left alone to avoid reapplying the grant.
            // This is not a general guarantee across all saves or mods.
            if (oldCap < 10000.0)
            {
                xsEffectAmount(cModResource, 32, cAttributeAdd, 10000.0, 1);
            }
            float newCap = xsPlayerAttribute(1, 32);
            int after = newCap;
            xsChatData("FM v0.0.3: cap after = %d", after);
            if (oldCap < 10000.0 && newCap < oldCap + 10000.0)
            {
                xsChatData("FM v0.0.3: increase incomplete for P%d", 1);
            }
            freedomModePopulationProbeV3Ready = true;
            xsDisableSelf();
        }
    }
}

rule freedomModePopulationProbeV3Verify
    active
    minInterval 10
    maxInterval 10
{
    if (freedomModePopulationProbeV3Ready && xsGetPlayerInGame(1))
    {
        int persisted = xsPlayerAttribute(1, 32);
        xsChatData("FM v0.0.3: delayed cap = %d", persisted);
        xsDisableSelf();
    }
}
