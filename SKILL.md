---
name: cosmological-calculator
description: Exact observational cosmology calculations using Astropy (Flat Lambda-CDM). Use whenever a user asks for cosmological distances (comoving, luminosity, angular diameter), cosmic age, lookback time, Hubble parameter H(z), or Hubble tension comparisons between Planck 2018 and SH0ES at a given redshift z.
---

# Cosmological Calculator Skill

This skill connects the AI agent to an exact numerical integration engine (`astropy.cosmology`) to eliminate LLM arithmetic hallucinations in astrophysics and observational cosmology.

## When to Use This Skill
Trigger the MCP tools whenever the user mentions:
- Redshift ($z$) distance conversions (Megaparsecs or light-years)
- Luminosity distance ($d_L$), comoving distance ($d_C$), or angular diameter distance ($d_A$)
- Distance modulus ($\mu = m - M$) for Type Ia supernovae or standard candles
- Age of the universe at redshift $z$ or photon lookback time ($\text{Gyr}$)
- Expansion rate $H(z)$
- Quantifying the **Hubble Tension** between early-universe CMB (**Planck 2018**) and local distance-ladder (**SH0ES**) measurements

## Tool Selection & Execution Rules

1. **`hitung_jarak_kosmologi(z)`**
   - **Input:** `z` (float, must be $\ge 0$).
   - **Output:** $d_C$, $d_L$, and $d_A$ in $\text{Mpc}$ under Planck 2018 ($H_0 = 67.66\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_{m,0} = 0.30966$).
   - **Rule:** Never estimate Friedmann integrals manually; always call this tool first.

2. **`hitung_waktu_kosmologi(z)`**
   - **Input:** `z` (float, must be $\ge 0$).
   - **Output:** $H(z)$ in $\text{km s}^{-1}\text{ Mpc}^{-1}$, cosmic age at $z$ in $\text{Gyr}$, and lookback time in $\text{Gyr}$.

3. **`bandingkan_hubble_tension(z)`**
   - **Input:** `z` (float, must be $> 0$).
   - **Output:** Side-by-side comparison of $d_L$ ($\text{Mpc}$) and distance modulus $\mu$ ($\text{mag}$) between Planck 2018 ($H_0 = 67.66, \Omega_{m,0} = 0.30966$) and SH0ES ($H_0 = 73.04, \Omega_{m,0} = 0.315$), including absolute and percentage differences.

## Edge Cases & Physical Interpretation
- If $z < 0$: Do not call the tools for cosmological expansion; explain that negative redshift (blueshift) is dominated by local peculiar velocity rather than Hubble flow.
- If $z > 1100$: Mention the recombination epoch warning returned by the tool, noting that optical observations cannot penetrate the ionized plasma prior to CMB decoupling.
- When reporting results, explicitly cite the cosmological model parameters (`H0` and `Om0`) returned in the JSON payload.