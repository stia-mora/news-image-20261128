[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261128-2f6fed)](https://make.fun/c/news-image-20261128)
[![reward](https://img.shields.io/badge/reward-%24100%20USDC-gold)](https://make.fun/c/news-image-20261128)
[![rank](https://img.shields.io/badge/rank-awaiting%20judging-lightgrey)](https://make.fun/c/news-image-20261128)

# The World Today — 28 November 2026

A newspaper front page summing up the world's news of **Saturday 28 November 2026** in one image: the day's most consequential stories across regions and fields, drawn from scratch with Python + PIL (vector shapes and Liberation fonts only — no photos, no copied images).

![The World Today — 28 November 2026](entry.png)

## The stories

- **Lead — Afghanistan:** An explosion at an explosives depot beside a middle school in Asadabad, Kunar province, killed seven students and injured nearly 100 people on Saturday morning; officials blame negligence at the depot. *(AP / Reuters)*
- **Ukraine war:** Russia says its air defences shot down 1,246 Ukrainian drones overnight, a record claim that could not be independently verified; Ukraine says Russia launched 162 drones. Kyiv has proposed a Black Sea ceasefire to let food exports flow; Moscow has not yet replied. *(Reuters)*
- **Taiwan:** Local elections across 22 cities and counties, plus a referendum on reversing the nuclear-free energy policy; the opposition Kuomintang held Taipei and New Taipei. China sent 33 warplanes and eight warships around the island. *(Reuters)*
- **Australia:** Conservatives won a landslide in Victoria's state election, ending 12 years of Labor government; Liberal leader Jess Wilson is set to become the state's first popularly elected female premier. *(Reuters)*
- **Kenya:** A court in Mombasa found doomsday cult leader Paul Mackenzie guilty of the manslaughter of 123 of his followers, who he told to fast to death in Shakahola forest. *(Reuters)*
- **In brief — Gulf:** US forces disabled the Palau-flagged ship Pacific Archer in the Gulf of Oman, saying it tried to breach the Iran blockade; Iran vows to defy the Hormuz blockade. *(Reuters)*
- **In brief — Gaza:** An Israeli strike killed two Médecins Sans Frontières staff outside a clinic in Gaza City; the Israeli military acknowledged the strike; MSF staff killed in Gaza now number 17. *(Reuters / AP)*
- **In brief — Spain:** Voters go to the polls on Sunday in a snap general election, with final polls putting the conservative People's Party ahead of Prime Minister Pedro Sánchez. *(Reuters)*
- **In brief — Myanmar:** An airstrike on a wedding venue killed about 20 people. *(Reuters)*
- **Markets:** S&P 500 +1.6%, Shanghai +3.73%, Brent crude near $91 a barrel.

## How it is built

`draw_entry.py` draws the front page (1024×1024 PNG) with Pillow: masthead with the date, lead story, four secondary stories, a briefs strip and a markets bar. `main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), verifies it is a PNG within 1 MiB, and prints its size and sha256. Both runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Entry for the [news-image-20261128](https://make.fun/c/news-image-20261128) competition on make.fun ($100 prize pool).
