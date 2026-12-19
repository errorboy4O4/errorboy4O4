# Profile assets

Animated SVGs for the profile README. There is no script in them and no web font: text is set in [Mona Sans](https://github.com/github/mona-sans) (SIL Open Font License) and stored as outlines.

- `hero/` is the hero in use. Each dot is one test conversation from the six scored runs in [multi-agent-customer-support](https://github.com/errorboy4O4/multi-agent-customer-support/tree/main/evals/results/suite): 275 passes, 24 failures, 1 provider error.
- `cards/` has the project cards. The figures come from each project's README.
- `alternatives/` has the two heroes that were not chosen: `weight` (a wave of font weight through the name) and `layers` (the support system as stacked planes).
- `src/` has the generators.

Every image comes in light and dark, plus a `-narrow` version for phones.

To rebuild, from `src/`:

```sh
npm install @fontsource-variable/mona-sans
pip install fonttools brotli uharfbuzz
python heroes.py out path/to/multi-agent-customer-support/evals/results/suite
python cards.py out
```
