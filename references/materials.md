# Synthetic skin, silk, plastic, ceramic and plates

Choose a body part that moves and a part that holds its shape. Draw the join before you pick a color. A **plate** describes a separate part. **Ceramic**, **plastic** and **alloy** describe what a part could be made of. **Matte**, **satin** and **gloss** describe finishes. A smooth white cheek alone tells you very little about its construction.

## Choose a surface

Open [the six examples](tide.html#materials) and use **Detail**. The first three show versions of Lure. The others show different subjects and lighting. These are art directions for original work. The names describe the intended appearance. A still cannot identify a shader or prove what a part is made of.

| Direction | What to see up close | What happens when it moves |
| --- | --- | --- |
| [Silk or “string” skin](silk.html) | A continuous face. Minute parallel lines appear in the turn of a cheek or lid. Each line is too soft to cast a distinct shadow. | A blink shortens the visible patch. The grain travels with the skin while light picks out different parts of it. |
| [Fine knit](tide/lure-knit.jpg) | Tiny repeating stitches wrap the nose and continue into shade. A printed stroke sits on the loops. | Bunch rows inside a bend and spread them over the outside. |
| [Exposed cords](tide/shear-face.jpg) | Individual bundles overlap, pass under a clamp and throw shadows onto one another. | Follow two anchors. Pull the outside taut and let slack collect where the distance shortens. |
| [Molded plastic](backlook.jpg) | On the red courier, rounded lid rims, cheek, nose and lip bow carry one pigmented surface. A fine texture softens the reflection. The rim turns back toward a dark cap. | For a rigid mask keep the rim fixed and move the globe inside it. For flexible skin, specify a soft elastomer and let the reflected shape narrow with the smile. |
| [Ceramic](tide/hush-face.jpg) | On Hush, a lavender plane turns into a precise eye opening. Light gathers on the nose. Try a glazed face with a soft reflection of the lamp or a dry, unglazed finish with a much broader response. | Keep the fired part rigid. For a moving lid or mouth, end it clear of the fold and reveal a flexible insert or a separate part beneath. |
| [Fitted plates](tide/lure-plates.jpg) | On Lure, a raised cheek edge interrupts the light. The fine brushing and long highlight belong to this alloy version. | Give each piece a seat and clearance. Its edge holds its shape as the jaw opens. Its shadow can change width. |

**Separate the choices.** Imagine the same pair of cheek plates in one color under one lamp. Keep the overlap and swap the finish. A molded return lip and a tooling line suggest plastic. A glaze ending at a dry, exposed rim suggests fired clay. Fine brushing can stretch a reflection across alloy. Now hold the finish fixed and remove the overlap. If the plate still reads as a separate piece, find the remaining clue. A painted stripe can change gloss without casting a shadow.

## The soft facial finish

Open [Silk under light](silk.html). Compare **Earlier**, **Glare** and **Silk** at the lid, cheek, nose and lips. These are still renders. The controls below them move the light and simulate distance on a separate swatch.

![Lure with faint grain below the eye and soft matte lips](tide/lure-face.jpg)

**Read the reference.** In the cool close-up with luminous square pupils, the fine lines are easiest to see on the lit cheek beside the nose and over the upper lid on the shadowed side. They also appear at the outer turn of the face. The nose and lips are much softer. A little light pools on the lower lip. The still gives much less evidence for individual fibers there. Lure interprets this with a quieter lid, a more matte mouth and a more isolated cheek patch.

**Carry one finish across the face.** Start with a smooth form and a broad, soft reflection. Imagine a fine grain continuing beneath the surface. Let a few areas resolve where light turns into shade. The lines bend together, stay close to the local color and dissolve at both ends. Follow each plane instead of stamping identical stripes across the face. A darker lip pigment can share the same finish.

| Landmark | What to direct | What to preserve |
| --- | --- | --- |
| Upper lid | Carry short, almost invisible strokes over the curved lid toward its rim. Let the fold swallow them. | The opaque rim occludes the iris. Reserve the bright point for the eye inside. |
| Cheek | Let a closely spaced run resolve beside the nose, shorten toward the eye and soften toward the jaw. | A soft, uninterrupted contour. Keep print sharp enough to distinguish it from the grain. |
| Nose | Compress the grain around the bridge and let it nearly disappear on the round tip and nostril wing. | The small shadow inside the nostril and the plane above the mouth. |
| Lips | Turn the same finish over the bow and lower lip. Allow one soft reflected patch. Remove vertical cuts, individual wet streaks and a bright outline. | The mouth gap, corners and change of angle between the two lips. |

**In an image brief**, try “A soft, continuous synthetic skin. Hairline parallel grain briefly comes into focus beside the nose and across the turned upper lid. It fades over the nose wing. Soft color rolls over the lips with one dim reflection on the lower curve. Keep the eye opening, mouth gap and cheek print precise.” The [portrait prompts](tide-prompts.md#lure) include discarded experiments with engraved lines and bright highlights. Use the finished image to judge their effect.

**In a renderer**, start with a nonmetallic surface. Keep the reflection and soften it with roughness. If the shot allows, broaden the source. Fix the grain to the deforming surface using UVs or rest coordinates. Vary local color slightly along one family of lines and keep the normals smooth. For the stylized swatch, a soft midtone mask controls visibility while the pattern stays in place. Filter out the grain as its spacing approaches a pixel. Test a slow turn for shimmer or lines sliding over the face.

Bare ceramic, plastic and soft polymer can all use a dielectric base. Use finish, thickness and construction to separate them. Set metalness for the exposed material. A bright reflection alone is poor evidence of metal. See [Filament on roughness and reflectance](https://google.github.io/filament/main/materials.html) and [Adobe’s OpenPBR guide](https://experienceleague.adobe.com/en/docs/substance-3d/general-knowledge/openpbr/openpbr-overview) for the rendering controls.

**At delivery size**, squint or reduce the image to a thumbnail. The smooth cheek and the direction of the glance should survive. At full size the lines should emerge locally. If the lines look like wrinkles, reduce contrast and depth. If the skin looks pebbled, replace random bumps with a much more orderly, directional pattern. If it looks like a fabric hood, remove the crossing threads. Keep edge detail elsewhere in focus.

## Woven surfaces and exposed strands

In [Reed’s portrait](hair/stamp.jpg) the short [hair](hair.md#long-hair) ends in dense, softly irregular steps against the ear unit. Fine silk skin turns over the brow, where a few orange checks sit flush. The black ribs under the jaw stay seated. In the [wide shot](hair/vault.jpg), the much longer free fibers separate from the shoulder and catch light in groups.

Open [Bungie’s Midnight Decay artwork](https://images.contentstack.io/v3/assets/blte410e3b15535c144/blt0ea3049145321315/696ad725f949960008bfa242/Marathon_Midnight_Decay_Composite.jpg) at full size and follow the foreground Thief from forehead to neck. Three different scales coexist.

- **Fine loops.** The tiny repeating knit follows the round of the nose and the changing width of a lid. The cheek still reads as a single smooth plane at a distance. In a new portrait, turn the rows with the surface and let them narrow as they roll away from the light.
- **Bands across the face.** Dark paths change width around the eye and continue over the chin. Trace the ones that obey facial relief. A printed band can run over a lip without cutting a groove into it. If a band is an exposed bundle instead, give its edge a little depth and show where it disappears.
- **Free strands.** Ridged ribbons sit beside much narrower cords around the temples. The ribbons have cut ends. They cross the face, cast shadows and come clear of its contour. Several fibers can catch one long glint when they turn together.

For an original exposed muscle, place both anchors. Fan the strands over the widest part, gather them at the narrow end and let a few highlights separate. At a bend keep the outside taut and compress the inside. In [Shear’s shoulder](tide/shear-face.jpg), compare the black bundles passing under the clamp with the red material folded over them. In [Lure’s legs](tide/lure.jpg), follow the strands under the knee guard. Check the silhouette at [lineup size](tide/lineup.jpg). It should still describe a solid limb.

In [Suture’s portrait](tide/suture-face.jpg), compare the brushed light over the silver hair with the bright edge of the brow inlay. The edges of the cut soften into fine tips. The bar ends abruptly. On [Lure’s knit brow](tide/lure-knit.jpg), the loops continue into the socket shadow.

## Where a plate begins

Follow a reflection until it breaks. A printed rule borrows the highlight beneath it. A fitted plate can end that highlight, throw a small shadow and pick up a second reflection on its bevel. Look for an anchor and a free edge. A thin deposit, a pad and a separate hard part can all be white.

| Study | Detail to inspect | Try on an original design |
| --- | --- | --- |
| [Triage, Weaponless 018 and Blog 005](https://press.bungie.com/Runner-Shell-Dev-Insight-press-kit) and [Kwan’s face studies](https://tobiaskwan.artstation.com/projects/yA0Aon) | The pale bridge marks lie flush. The jaw surround changes the profile. The ear block stands proud of both. Light on the dark lips carries the expression. | Keep an individual's facial proportions and characteristic glance. Fit a new support around the cheek, then check the mouth in profile. |
| [Vandal, Weaponless 017](https://press.bungie.com/Runner-Shell-Dev-Insight-press-kit) | Fluted groups end bluntly at the fringe. A loose sleeve hangs clear of the long blue elbow reflection. A lip splits the pink cuff. | End ribbing at the cut, give cloth an underside and let the next length of arm take one unbroken reflection. |
| [Glacial Impact Destroyer](https://images.contentstack.io/v3/assets/blte410e3b15535c144/bltf985756e86a05205/6a0389626e09720ffd810e38/MAR_S1_Ranked_Rewards_Destroyer_V1_3840x2160.jpg) | Small pale knuckle caps interrupt a perforated-looking glove. The cuff overlaps a longer forearm panel. Even the rigid parts retain fine grain. | Open the fingers. A plate can span the back of a hand and split at the knuckles. Put tiny symbols where the flex reveals them. |
| [Sentinel, Season 2 shots 006 and 014](https://press.bungie.com/Marathon-Season-2-launch-press-kit) | A numbered shoulder curves around the arm. Mesh appears near the bent elbow. Two rails grip a much squarer thigh case. | Give a flexible sleeve a soft roll and a heavy box a hard lower edge. Show how the belt takes the load. |
| [Bishop, Deathmatch 37 and 50](https://press.bungie.com/Marathon-Symbiosis-press-kit) | A dark round joint remains visible behind slab edges. Layered vanes catch narrow streaks of light. The long forearm holds a broad graphic. | Keep the socket in shadow beneath a bright plate. Check the clearance in a crouch before wrapping a print over it. |

These are visual observations. They support choices about shape, tension and finish. A still alone rarely identifies the actual substance or shader.

## Vary the whole cast

Give each person one surface that catches the eye and one that explains how it works. Keep a region quiet enough to see the difference.

| Start from | First impression | Close inspection |
| --- | --- | --- |
| [Lure](tide/lure-face.jpg) | Dark, sculpted features between pale supports | Compare the fine grain inside the cheek tone with the much coarser strings behind the jaw. |
| [Moor](tide/moor-face.jpg) | One continuous blue reflection | Find the black edge beneath the visor, its rigid perimeter and the soft rings below it. |
| [Shear](tide/shear-face.jpg) | A white folded brow above a red point | Read the thickness of the sheet, the gathered collar and the strands turning beneath a brace. |
| [Hush](tide/hush-face.jpg) | A nearly unbroken lavender plane | Keep the surface still enough to see the lower lid and the fine tension at the lips. |

**A useful test** is to crop out the color cues and trace a single path from soft to hard. At full size the transition should be physically legible. At small size the major planes should survive after the fine grain disappears. If the strings become fur, gather them. If plating looks painted, show an overlap at a turn. If every feature looks chrome, give only one surface the long, sharp highlight.

## A forming shell

[Bungie describes shell weaving](https://www.bungie.net/7/en/News/article/marathon-collectors-edition-available-now). In [Alejandro Robledo Mejía’s trailer development](https://www.rmadesign.tv/marathon), guided fibers form a network that merges into a continuous outer layer. The [manufacturing studies](runners.md#inside-the-face) show other ways to stage that moment. Decide which stage the image shows. In a finished shell, one exposed interval behind an ear may explain the process better than loose threads over every surface.
