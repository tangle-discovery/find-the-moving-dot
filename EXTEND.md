# Extend "Find the dot that moves"

`index.html` is the whole game in one file: four photos, the measured places and the code. Open it in a browser, there is no build step.
`check.py` compares the dot with NASA's record of where Eris was. Run `python3 check.py`.

## Where things are in index.html
- The four photos are the `<img>` tags inside `#pic`. All four show the same patch, lined up by whole pixels.
- `const D=` holds the data. `eris` is the dot's place in each photo, as `[x, y]` in units where the picture is 1010 wide, with y from the top. `hours` is the time since photo 1. `when`, `gap` and `id` name the photos. `still` lists stars that do not move, `rays` lists camera flaws, `asteroid` and `dust` are other things a player may tap, and `box` is the hint area.
- `ARC` is the size of one unit in arcseconds.
- `TEXT` holds each step of the game: `find`, `found`, `how`, `predict`, `reveal`.

## Good first additions
1. **A harder round.** Add a step after `reveal` where the photos play faster, or where the player has to find the dot with only two photos.
2. **Another world.** Use photos of Haumea, Makemake or a near asteroid. You need three or four photos of the same patch from different nights, lined up on the stars, and the measured places for `D`. In `check.py`, change `WORLD` and `PLACE`. We have only done this for Eris, so expect the lining up to be the real work.
3. **Your own sky.** Photos of the same stars on different nights from a steady camera, with a bright asteroid in them. We have not tried this one.

## Credit you must keep
Photos: ESO, programme 080.A-9208(A), from the ESO Science Archive, under CC BY 4.0. Say what you changed. "About these photos" in the page lists what we changed.
