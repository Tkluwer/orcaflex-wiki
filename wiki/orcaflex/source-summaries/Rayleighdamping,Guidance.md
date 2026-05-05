---
title: "Rayleigh damping: Guidance"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Rayleighdamping,Guidance.htm"
toc_path: "Modelling, data and results|Lines|Rayleigh damping"
source_hash: "780bb3385893a009d9365bed7c837837dea55025.html"
topics: ["Rayleigh damping", "guidance", "best practice", "over-damping", "structural damping", "lines", "turbines", "hysteretic bend stiffness"]
entities_referenced: ["Line", "Turbine", "Turbine Blade"]
concepts_referenced: ["Rayleigh damping", "damping ratio", "over-damping", "stiffness proportional damping", "mass proportional damping", "hysteretic bend stiffness", "geometric stiffness", "internal friction", "DNV OS F201"]
related_pages: ["Rayleighdamping.md", "Linetypes,Data.md", "Turbines.md"]
last_ingested: "2026-05-05"
---
# Rayleigh damping: Guidance

## Summary
This page provides practical guidance on the proper use of Rayleigh damping in OrcaFlex. It warns about the risk of artificially over-damping high or low frequency responses and recommends a systematic procedure: identify critical load cases, run undamped, determine the frequency range of the response, then apply mass-and-stiffness proportional damping at the min and max frequencies. It covers special considerations for subsea lines (where hydrodynamic drag usually dominates), in-air lines (where structural damping is significant), turbine blades (rigid body motion), and unbonded flexible risers (where hysteretic bend stiffness is preferred over Rayleigh damping).

## Key Content

### Variation of damping ratio

Classical Rayleigh damping is viscous damping which is proportional to a linear combination of mass and stiffness. The damping matrix $\mat{C}$ is given by $\mat{C} = \mu\mat{M} + \lambda\mat{K}$, where $\mat{M}$ and $\mat{K}$ are the mass and stiffness matrices respectively and $\mu$ and $\lambda$ are constants of proportionality.

Rayleigh damping does afford certain mathematical conveniences and is widely used to model internal structural damping. One of the less attractive features of Rayleigh damping however is that the achieved damping ratio $\xi$ varies with response frequency. The stiffness proportional term contributes damping that is linearly proportional to response frequency and the mass proportional term contributes damping that is inversely proportional to response frequency.

### Artificial over-damping of system response

Consider a system which has two primary responses: one at the wave frequency and the other at a much lower frequency, for example due to vessel drift. Clearly Rayleigh damping constants must be chosen carefully to avoid the mass proportional term resulting in over-damping of the low frequency response.

It is common practice to do this by using the stiffness proportional term only. For example the DNV dynamic riser code DNV OS F201 (appendix A, K103) makes the following recommendation: "*it should also be observed that the mass proportional damping would give damping due to rigid body motions. The mass proportional damping is therefore normally neglected for compliant structures undergoing large rigid body motions.*" In other words the recommendation for such systems is to use stiffness proportional damping.

This is a good argument. However, an analogous argument can also be made about any high frequency response. If only stiffness proportional damping is used then any high frequency response will be over-damped. It is quite common for systems to have responses at frequencies higher than the wave frequency and, since high frequency responses are often damaging to a system it is important to model them accurately. Stiffness proportional damping is however very effective at artificially removing high frequency responses from an analysis: this is a danger that must be avoided.

### Avoiding over-damping of system response

We recommend the following procedure for applying Rayleigh damping:

1. Identify a number of critical load cases.
2. Run these cases *without* Rayleigh damping.
3. Identify the minimum and maximum frequencies present in the system response, $f_\textrm{min}$ and $f_\textrm{max}$.
4. Apply mass and stiffness proportional Rayleigh damping with response periods $1/f_\textrm{min}$ and $1/f_\textrm{max}$.

This technique will apply the specified damping ratio at responses with frequency $f_\textrm{min}$ and $f_\textrm{max}$. For frequencies in between $f_\textrm{min}$ and $f_\textrm{max}$, the damping ratio will be less than the specified damping ratio which ensures that artificial over-damping is avoided.

> **Note:** While this approach avoids over-damping, it could be argued that the response will instead be under-damped. Generally, this conservative under-damping is however far less important than the non-conservative over-damping that we are trying to avoid.

If your system response is concentrated at the wave frequency for all critical design cases, rather than across a range of frequencies, then it is safe to apply stiffness proportional damping.

### Discussion

The procedure described here will help you avoid non-conservative over-damping of high or low frequency responses in your system. However, it is quite laborious and time consuming. Can we adopt a simpler approach?

For a great many of the systems that are analysed by OrcaFlex it turns out that structural damping has little or no effect on system performance. For subsea lines the structural damping is usually negligible in comparison with the damping due to hydrodynamic drag, and so Rayleigh damping can usually be ignored for analysis of subsea lines. If you have such a system which *does* show significantly different responses when Rayleigh damping is applied, you should check that this is not in fact due to the over-damping issues described above.

For in-air lines (e.g. jumper hoses) the situation is different. These lines have no hydrodynamic damping and so the structural damping can be significant. For such lines it is very easy for resonant responses to be excited, and if no damping is included then these responses do not decay. In this situation, Rayleigh damping can be very useful -- it is, of course, important to apply it carefully, as described above.

For turbines, the blades undergo rigid body motion as the rotor turns. Mass proportional damping and stiffness proportional damping applied to geometric stiffness can damp rigid body motion and, if the turbine is rotating, these damping models are inappropriate.

One common phenomenon that is sometimes modelled with Rayleigh damping is the damping due to internal friction between layers of a pressurised, unbonded flexible riser. This effect is strongly amplitude dependent and is poorly represented by Rayleigh damping. The problem is that the damping ratio depends on the amplitude of response, making it very difficult to set and load-case dependent. Instead we recommend that you use a hysteretic bend stiffness which gives a more accurate model of the riser in this situation.

## Cross-References

- [[Rayleighdamping.md|Rayleigh damping]] -- the Rayleigh damping data form and theory
- [[Turbines.md|Turbines]] -- turbine modelling
- [[Linetypes,Data.md|Line types: Data]] -- line type data including hysteretic bend stiffness

The following pages are referenced from this source but have not yet been ingested:
- Referencesandlinks.htm (DNV OS F201)
- Linetypes,Structuredata.htm (hysteretic bend stiffness)
