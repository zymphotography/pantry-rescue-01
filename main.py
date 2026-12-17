"""Midnight pantry rescue recipe card (600-950 characters, cap 1000)."""

CARD = """MIDNIGHT PANTRY RESCUE: CRISPY GARLIC RICE
Serves 1 tired cook. No shop trip.
Ingredients: 200 g cooked rice (cold is best), 1 egg, 15 g butter
or oil, 2 garlic cloves sliced, 10 g soy sauce, 5 g sugar,
2 g chilli flakes, 30 g frozen peas or sweetcorn, pinch of salt.
Method:
1. Heat the butter on medium until it foams, about 1 minute.
2. Fry the garlic 30 seconds until pale gold, never brown.
3. Add rice in one layer. Press flat and leave 2 minutes so the
   bottom crisps; that crunch is the whole point.
4. Push rice aside, crack in the egg, scramble 30 seconds, then
   fold through with the peas.
5. Pour soy sauce and sugar around the pan edge so it sizzles,
   toss 30 seconds, taste, add salt only if needed.
Pro tip: a 5 g squeeze of lemon or vinegar at the end wakes the
whole pan up without extra salt. No rice? Torn stale bread,
fried the same way, works shockingly well. Eat from the bowl."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    print(CARD)


if __name__ == "__main__":
    main()
