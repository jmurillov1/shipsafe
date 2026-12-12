# Return on security investment

Use it to compare controls or justify spending, after rating the risk. Formulas from ENISA, "Introduction to Return on Security Investment" (2012).

```text
ALE  = ARO × SLE
ROSI = (ALE × mitigation ratio − cost of solution) / cost of solution
```

- **SLE**, single loss expectancy: total cost of one incident, direct and indirect.
- **ARO**, annual rate of occurrence: how often it is expected per year.
- **ALE**, annual loss expectancy.
- **Mitigation ratio:** share of the loss the solution prevents.
- **Cost of solution:** yearly cost, including installation, training and maintenance.

## Rules

- Ask the user for their figures, preferably from their own incident history. Label every assumed value.
- Calculate with a low and a high estimate and show both. ALE and mitigation are estimates, so the result is approximate.
- A positive ROSI does not replace obligations: a legally required control is not optional.

Source: <https://www.enisa.europa.eu/publications/introduction-to-return-on-security-investment>. © ENISA 2012; reproduction authorised provided the source is acknowledged.
