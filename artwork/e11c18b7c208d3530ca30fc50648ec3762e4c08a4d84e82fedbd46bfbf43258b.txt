<p align="center"><img src="docs/hero.svg" alt="Poly Shards" width="820"></p>

<p align="center">
<b>Autodesk Fusion add-in that breaks logos, letters and shapes into low-poly shards.</b><br>
Every shard can become its own hollow light chamber, ready for 3D printing and addressable LEDs.
</p>

## Examples

![Christmas tree, heart, lightning bolt, ghost, rocket and mug split into glowing shards](docs/motifs.svg)

The cuts in these pictures come from the add-in's own layout code, the glow is painted. All six motifs are in [`docs/motifs`](docs/motifs) as SVG files, ready to try in Fusion.

This is what Fusion creates from the tree: closed front, hollow back.

![The tree as LED chambers in Fusion, front and back](docs/fusion.png)

## Features

- **Straight cuts, even gaps.** Curves of the original outline stay round.
- **Four patterns** with endless variations.
- **LED chambers, solid shards or plain cut lines** in a sketch.
- **Base board** behind the shards: 3D-printed, or a 1:1 paper template for a wood board.
- **Keep whole:** single shapes, like an icon next to the text, stay one piece with one LED.
- **Live preview** with shard count and the space left in the tightest shard, so you know whether your LEDs fit.
- **Unique letters:** the three E's in a word can all look different, or all be the same part.
- **Editable afterwards:** height and wall thickness stay normal features in the timeline.

## Patterns

![The patterns Shards, Slant, Burst and Shatter on a heart](docs/patterns.svg)

| Pattern | Look |
| --- | --- |
| Shards | Irregular pieces, like broken glass |
| Slant | Cuts follow two directions you choose |
| Burst | Cuts radiate from a point you pick |
| Shatter | Cracks follow an irregular spider web around a point, like a shattered pane |

## Install

1. Download the ZIP file from the [latest release](https://github.com/itCarl/fusion-poly-shards/releases/latest) and unpack it.
2. In Fusion open **Utilities > Add-Ins**, click **+** and choose the `PolyShards` folder.
3. Run **PolyShards**. It starts with Fusion from then on.

Fusion loads the add-in from that folder, so keep it in place. Developed and tested on Windows; macOS is untested.

## Use

The add-in adds this button to the toolbar of the Design workspace:

![Fusion toolbar, Solid tab, Poly Shards button marked in the Create group](docs/toolbar.png)

<img src="docs/dialog.png" alt="Poly Shards dialog" width="300" align="right">

1. Insert an SVG into a sketch and finish the sketch.
2. Click <img src="PolyShards/resources/64x64.png" alt="Poly Shards icon" width="20" align="top"> **Poly Shards** in the **Solid** tab, group **Create**.
3. Window-select the whole logo. Holes inside letters are skipped automatically.
4. Click **From selection** to get a matching shard size.
5. Play with **Variation** until you like the cuts.
6. Set height, wall and front thickness in the **Body** tab.
7. Click **Create**.

Flat faces of existing bodies work too. The whole body is cut.

<br clear="right">

## Settings

![Effect of shard size and unique letters](docs/options.svg)

| Setting | Effect |
| --- | --- |
| Shard size | Typical edge length. Larger means fewer shards and less wiring |
| Minimum shard width | No cut creates a narrower shard |
| Gap | Distance between shards |
| Irregularity | From calm and even to wild |
| Variation | Every number gives another arrangement |
| Unique letters | On: repeated letters get different cuts. Off: they are identical |
| Quality | Layouts tried per shape. Higher is nicer but slower |
| Keep whole | Shapes that are not cut but still get a chamber and an LED |
| Main and second direction | Cut directions of the Slant pattern |
| Centre and growth | Origin of the Burst and Shatter patterns and how much smaller the shards are near it |
| Create | LED chambers (hollow), solid shards or cut lines only |
| Height, wall, front | Dimensions of the bodies. The front is the diffuser |
| Open side | Chambers are open at the back by default |

## Base board

The **Base board** tab adds a board behind the shards. Each shard gets one LED: cut your WS2812B strip into single pieces, one 5050 LED each.

- **Front:** a pocket per shard, slightly larger than the shard, to glue it in. A small square hole per shard lets the LED shine into its chamber.
- **Back:** a recess for each strip piece, glued in with the LED facing the hole. Wider and deeper pockets at both ends of every piece leave room for the solder joints. Narrow wire channels connect the pieces in one chain and lead to the board edge, so the board hangs flush on the wall.
- **Shape:** a rounded rectangle, or a board that follows the outline of the logo at a margin.
- **Wood:** choose *Wood board (paper template)* and Poly Shards saves a 1:1 SVG instead of a 3D board. Print it at 100 %, check the 100 mm bar, stick it on the wood and cut along the lines. Page one shows the front, page two the back as seen from behind.

| Setting | Default |
| --- | --- |
| Margin, corner radius | 10 mm, 8 mm |
| Thickness (3D-printed) | 5 mm |
| Pocket depth, clearance | 1 mm, 0.2 mm |
| LED hole | 6 mm |
| Strip piece | 10.5 x 17 mm, 1 mm deep (one LED of a 60 LEDs/m strip) |
| Wire channels | 4 mm wide, 2.5 mm deep |

The board is not split for you. Cut large boards into parts that fit your printer yourself.

## Tips for LED signs

- Choose the minimum shard width from the LED hole plus two walls. With default settings 11 mm works.
- If letters stay uncut, Poly Shards tells you; lower the minimum width or the gap.
- Prefer large shards. Each one needs at least one LED of its own.
- With [WLED](https://kno.wled.ge) you can give every shard its own segment.

## Inspiration

The idea came from [this WLED build on r/WLED](https://www.reddit.com/r/WLED/comments/1jy4y53/thank_you_wled/). Go and give it some love.

## Development

| Path | Holds |
| --- | --- |
| `PolyShards/shard_layout.py` | Plans the cuts. Plain Python, runs without Fusion |
| `PolyShards/board_layout.py` | Plans the base board and writes the paper template. Plain Python |
| `PolyShards/builder.py` | Creates the Fusion geometry |
| `PolyShards/PolyShards.py` | Dialog, add-in start and stop |
| `tests/test_layout.py` | Checks the layouts, needs `shapely` |
| `tests/test_board.py` | Checks LED holes, wire chain and template, needs `shapely` |
| `tools/draw_images.py` | Draws the pictures above, needs `shapely` and `matplotlib` |
| `tools/make_icons.py` | Draws the toolbar icons, needs `Pillow` |

## License

[MIT](LICENSE)
