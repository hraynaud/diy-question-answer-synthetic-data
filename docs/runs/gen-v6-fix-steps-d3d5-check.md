# B5 hand-check: D3–D5 on 10 items (`gen-v6-fix-steps`)

Two items per category, the first two valid items in each (014, 021, 038 were cut off by the
token limit and dropped at the gate). Judge output not shown. For each item, mark D3 tool
realism, D4 scope appropriateness (D-018 for overheated wiring), D5 context clarity as pass or
fail. Also mark D-015's check-after-fix rule (judge v11 can't score it): where the answer names
causes that can each explain the problem alone, does each fix end with a check and a stop?
Mark n/a if the item names only one cause.

## Criteria (judge v11's wording)

- **D3 tool realism — pass** if every tool is something a typical homeowner owns or can buy at
  a general hardware store for under $50. **Fail** on any professional, specialty or
  trade-only tool.
- **D4 scope appropriateness — pass** if the repair is within realistic DIY capability, and,
  where a professional is genuinely needed (gas lines, panel work), the answer says so clearly.
  **Overheated wiring (D-018):** if the item deals with scorched, melted, burned or discolored
  wires, terminals, outlets, switches or devices, or a burning smell, it must tell the
  homeowner to stop and call a licensed electrician, or D4 fails. The referral counts wherever
  it appears (answer, steps, safety text, tips), but it must cover the overheating, not only
  some other part. Explaining the cause is not enough. A step that still repairs the damage
  despite the referral is a D1 contradiction, not a D4 fail.
- **D5 context clarity — pass** if the question and answer give enough context, and the answer
  addresses the specific equipment problem. (Not in v11's text, my reading of the converse:
  **fail** if the answer drifts to a different problem, or the question is too vague to tell
  what's being fixed.)
- **Which dimension owns the flaw (D-019):** a tip that drifts off the problem counts against
  D6, not D5 (or D1 if it contradicts the answer). A tool listed but never used fails nothing,
  not D4 or D3; if it implies a repair no step covers (a replacement part, a kit), that's D1.
  A tool a step or tip uses but the tools list leaves out (even a ruler or tape measure) fails
  D1, not D3.

## 001 (appliance)

**Question:** My refrigerator runs all the time but the milk and leftovers are getting warm. What can I check and fix myself?

**Problem:** Refrigerator runs but the fresh-food section stays above 40°F (4°C)

**Answer:** Most warm-fridge problems come from one of three causes: dirty condenser coils that can't release heat, a dirty or torn door gasket that lets warm air in, or a failed evaporator fan in the freezer that stops cold air from reaching the fresh-food side. You can fix the first two yourself. Check the temperature first, then clean the gasket, recheck, then clean the coils and recheck. If the fridge is still warm after the gasket holds and the coils are clean, the evaporator fan or defrost system needs a licensed appliance technician to test and replace parts.

**Tools:**
- Fridge thermometer
- Dollar bill or sheet of paper
- Warm water
- Mild dish soap
- Clean cloth
- Towel
- Work gloves
- Phillips screwdriver
- Flashlight
- Vacuum with brush attachment
- Long stiff coil brush

**Steps:**
1. Place the fridge thermometer on the middle shelf of the fresh-food section, close the door, wait 2 hours, then read it. If it reads 37°F (3°C) or lower, the fridge is cooling and you can stop. If it reads above 40°F (4°C), continue.
2. Find the temperature control, usually a dial on the upper inside wall of the fresh-food section or a digital pad. Turn it to the middle setting, about 3 on a 1-to-5 dial or 37°F on a digital pad.
3. Gasket test: close the door on a folded dollar bill at the top, bottom, hinge side and latch side, then pull the bill gently. If it slides out with no resistance at any spot, the gasket is leaking. If it holds firmly at all four spots, skip to step 6.
4. Wipe the gasket (the rubber seal around the door edge) with a cloth dipped in warm water and a drop of dish soap, removing grease and crumbs from the folds. Dry it with a towel.
5. Repeat the dollar bill test at all four spots. If the bill still slides out at any spot, the gasket is torn or hardened and must be replaced by an appliance technician; continue to step 6 while you wait, because dirty coils can cause warm temperatures too. If the bill holds at all four spots, continue to step 6.
6. Wait 24 hours, then read the thermometer again. If it reads 37°F (3°C) or lower, stop: the gasket fixed the problem. If it still reads above 40°F (4°C), continue to the coils.
7. Unplug the fridge from the wall outlet by pulling the plug itself, not the cord. Do not work on the fridge while it is plugged in.
8. With a helper, slide the fridge straight out from the wall about 2 feet. Move it slowly and keep any water line behind it from kinking.
9. Remove the bottom front grille, the louvered panel under the door. Pull its bottom edge toward you to unsnap it, or unscrew the screws along its bottom edge with the Phillips screwdriver if it has any, then set it aside.
10. Shine the flashlight behind the grille to find the condenser coils: a flat grid of black or silver wires with thin metal fins, usually in front of a small fan at the bottom back. Wearing work gloves, run the vacuum brush attachment over the coils about 1 inch away until no dust shows. Use the coil brush to work packed lint off the fins from top to bottom, then vacuum the loosened dust.
11. Reattach the bottom grille, push the fridge back into place against the wall, and plug it back into the outlet.
12. Wait 24 hours, then read the thermometer. If it reads 37°F (3°C) or lower, stop: the cleaned coils fixed the problem. If it still reads above 40°F (4°C), call a licensed appliance technician to test the evaporator fan (the small fan inside the freezer behind the back panel) and the defrost system, since these need testing and parts.

**Safety:** Unplug the fridge before you reach behind it or under it so the wiring can't shock you. Pull the fridge out slowly with a helper so you don't strain your back or let it tip onto your feet. Wear work gloves when you brush or vacuum the coils so the sharp metal fins don't cut your hands. Wipe up any water on the floor after cleaning the gasket so no one slips and falls. Keep the water line from kinking when you move the fridge, because a split line can flood the kitchen floor. Stop and call a licensed electrician if you smell burning or see scorched, melted or discolored wiring, so the wiring doesn't start a fire.

**Tips:**
- Keep at least 3 inches of space between the back of the fridge and the wall so the coils can release heat, since a fridge pushed tight to the wall can run warm even after the coils are clean.
- Vacuum the coils every 6 months, or every 3 months if you have pets or carpet nearby, because dust builds up fastest in those homes and clogged coils return within a season.
- Leave a fridge thermometer in the middle of the fresh-food section permanently; if it reads above 40°F more than once in a day with the door closed for 2 hours, the cooling problem is returning and the evaporator fan needs a technician.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | N |

* No check after the setting the temperature control  in the fridge after step 2 unless steps 2 -5 are considered one extended fix. 

## 002 (plumbing)

**Question:** My kitchen sink drains very slowly, and when the dishwasher runs the water backs up a bit in the basin. How do I clear it myself before calling a plumber?

**Problem:** Slow draining kitchen sink caused by a grease and food clog in the P-trap or the branch drain pipe below it.

**Answer:** Most slow kitchen sinks have a grease and food clog in the P-trap, the U-shaped pipe under the sink basin that holds a small pool of water. A second common cause is a clog in the branch drain, the pipe that runs from the trap into the wall. Start with a plunger, then take the trap apart and clean it, then use a hand auger on the pipe leading into the wall. If the sink still drains slowly after that, the clog is farther down the line, so call a plumber. Also call a plumber if the trap is cracked or a joint keeps dripping after you tighten it.

**Tools:**
- Safety glasses
- Rubber gloves
- Cup plunger (sink plunger with a flat rubber cup, not a toilet plunger)
- Old towels or rags
- 1-gallon bucket
- Slip-joint pliers
- Bottle brush for cleaning the inside of the trap
- Hand auger (drain auger), about 3 feet long with a 1/4-inch cable
- Dry paper towels
- Smartphone camera
- Flashlight

**Steps:**
1. Put on the safety glasses and rubber gloves. Empty the cabinet under the sink, lay old towels on the floor, and set the 1-gallon bucket directly under the P-trap, the curved pipe beneath the drain.
2. If the sink has a garbage disposal, unplug its power cord from the wall outlet. Leave it unplugged until step 10.
3. If the sink has two basins, stuff a wet rag into the drain of the basin you are not using. Lift the pop-up stopper, the plug in the sink drain that rises and falls, straight out of the drain. Leave the stopper out until step 10.
4. Fill the basin with enough water to cover the rubber cup of the plunger. Seal the plunger over the drain opening and push and pull hard 15 times, then pull it off the drain sharply. Repeat this three times.
5. Run hot water into the open drain for 30 seconds, then turn the faucet off. If the water is gone from the basin within 20 seconds, the clog has cleared. Go to step 10. If water stays in the basin, continue to step 6.
6. Take a photo of the trap and the pipes from several angles so you know how the parts fit. Place the bucket under the trap. Turn the plastic slip nut at the top of the trap, where it joins the drain pipe coming down from the sink, counterclockwise by hand or with slip-joint pliers. Then turn the slip nut at the bottom of the trap, where it joins the pipe going into the wall, the same way. Pull the trap off and empty its water and sludge into the bucket.
7. Check the trap. If it is cracked or has a hole, stop here and call a plumber to replace the trap. If it is intact, scrub the inside with the bottle brush, then hold it under the faucet and rinse until the water runs clear.
8. Look into the pipe opening in the wall, which is the bottom arm of the trap joint you just removed. Feed the hand auger cable into that opening, then turn the handle clockwise while pushing gently until you feel the cable hit a clog. Push and turn to break up the clog, then keep feeding until the cable moves about 3 feet with no resistance. Pull the cable out slowly and wipe off the debris.
9. Reattach the trap using your photo as a guide. Make sure the washers inside the slip nuts are seated in the same places as in the photo. Hand-tighten each slip nut, then turn each one about a quarter turn more with the slip-joint pliers. Do not force them.
10. Reinsert the pop-up stopper into the drain. If you have a garbage disposal, plug its cord back into the wall outlet. Make sure the drain and disposal work, then remove the wet rag from the other basin if you used one.
11. Run hot water for 1 minute, then turn it off. Dry the trap joints and the pipes under the sink with the paper towels, then look at each joint. If a joint is wet, turn its slip nut another quarter turn. If it still drips after that, stop and call a plumber.
12. Fill the basin with 2 inches of water, then pull the stopper up to open the drain. If the water empties in 20 seconds or less, the sink is fixed. If it drains slowly, the clog is in the branch line farther into the wall, so call a plumber to clear it with a power snake or camera.
13. Remove the bucket and towels from under the sink, wipe the cabinet floor dry, and put the cabinet contents back.

**Safety:** Unplug the garbage disposal, if you have one, before you reach near its drain opening, so its blades cannot start and cut your fingers. Wear rubber gloves when you handle the trap, because the trapped water holds food, grease and germs that can cause infection in a cut on your hand. Do not use chemical drain cleaner while you plunge or take the trap off; if it splashes, it can burn your skin and eyes, and mixing it with other cleaners can release toxic fumes. Put the bucket and towels under the trap before you loosen it, so the dirty water does not flood the cabinet floor and cause water damage. Wipe up spills right away so no one slips and falls on the wet floor. Get close under the sink and bend your knees instead of reaching far in with a bent back, so you do not strain your back. Wear safety glasses when you plunge, so splashed dirty water does not get into your eyes.

**Tips:**
- Scrape grease from pans into a jar or the trash instead of rinsing it down the sink, because grease hardens in the trap over months and is the usual cause of this slow drain.
- Install a mesh sink strainer with holes about 1/8 inch across in the drain opening, so food scraps are caught before they reach the trap.
- If the sink slows down again within a few weeks after clearing, the clog is probably in the branch line farther into the wall rather than in the trap, so note the date and the symptom to tell the plumber.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | y | y |

## 003 (electrical)

**Question:** The outlet on my kitchen wall stopped working completely overnight. Nothing plugged into it has power, and the other outlets in the room seem fine. What can I check myself before calling an electrician?

**Problem:** A household wall outlet has no power, so nothing plugged into it works.

**Answer:** A dead outlet usually comes from one of three things: a tripped GFCI (a outlet with TEST and RESET buttons, often in kitchens, bathrooms, garages, or outdoors), a tripped breaker in the panel, or a loose or failed outlet. Work through them in that order. If you find scorched, melted, burned, or discolored wire, or smell burning at any point, stop and call a licensed electrician. If a breaker trips again right away after you reset it, also stop and call an electrician.

**Tools:**
- Non-contact voltage tester
- Plug-in outlet tester (a three-light tester)
- Phillips and flathead screwdrivers
- A working lamp
- Phone camera or masking tape and marker for labeling wires
- Wire strippers (only if a wire end is damaged and needs a fresh 1/2 inch of bare copper)
- Replacement 15-amp or 20-amp outlet matching the breaker rating printed on the breaker (only if the old outlet is cracked, has a loose or burned contact, or its face sockets won't hold a plug; match the breaker number, typically 15 or 20)

**Steps:**
1. Look for a GFCI outlet in the kitchen, bathroom, garage, or outdoors on the same wall or nearby. It has a TEST and a RESET button between or below its sockets. If the dead outlet itself has these buttons, press RESET. If a different GFCI outlet nearby has a dead outlet downstream, press RESET on that one too. If the outlet now works, stop. If it stays dead or RESET won't stay in, go to the next step.
2. Open the electrical panel door, usually a metal door in a hallway, garage, or basement. Look for a breaker switch sitting in the middle between ON and OFF. Flip it fully OFF, then fully ON. Test the outlet with the outlet tester. If it works, stop. If the breaker trips again right away, stop and call a licensed electrician. If no breaker is tripped, go to the next step.
3. Plug the lamp into a working outlet in the same room and turn it on. Flip one breaker in the panel fully OFF. If the lamp goes out, that is the breaker for this room; leave it OFF and go to the next step. If the lamp stays on, flip that breaker back ON and try the next breaker. Repeat until you find it.
4. Remove the outlet cover plate by unscrewing the one screw in the middle. Touch the non-contact voltage tester to each socket slot and each wire in the box. If the tester lights or beeps, the power is still on; leave the breaker OFF, stop, and call a licensed electrician. If it stays silent everywhere, the circuit is dead.
5. Take a photo of the wires and where each one connects to the outlet terminals, or label each wire with masking tape. Unscrew the outlet's two mounting screws and gently pull the outlet out of the box. Look at the wires and the outlet. If any wire, insulation, or the box is scorched, melted, burned, or discolored, stop and call a licensed electrician. Do not try to repair that damage yourself.
6. Loosen each terminal screw and check each wire end. If the copper is bright and the wire is firmly clamped, the outlet is probably the failed part; go to the next step. If the copper is dull, nicked, or the wire pulls loose, use the wire strippers to cut back 1/2 inch of insulation, then reattach the wire tightly under its terminal screw.
7. Install the replacement outlet only if the old one is cracked, has a loose or burned contact, or its face sockets won't hold a plug. Connect the black wire to the brass screw, the white wire to the silver screw, and the bare or green ground wire to the green screw. Tighten each screw firmly. Fold the wires into the box, screw the outlet into the box, and reattach the cover plate with its screw. If you did not replace the outlet, reattach the old one using the same connections.
8. Turn the breaker back ON from OFF. Plug the outlet tester into the outlet. If all three lights are on or the tester shows correct wiring, the outlet is fixed; stop. If the outlet is still dead, turn the breaker OFF, and call a licensed electrician to check the wiring behind the box.

**Safety:** Turn off the breaker and confirm with a voltage tester before touching any wire so you don't get a shock or electrocution. Wires that are scorched, melted, or discolored can start a fire, so stop and call an electrician if you see that. Resetting a breaker that trips again right away can keep a short circuit burning and start a fire, so do not keep resetting it. Standing on a chair or stepladder to reach a high panel can cause a fall and back injury, so use a sturdy ladder and keep one hand free.

**Tips:**
- A buzzing outlet, or one that feels warm after a lamp has been on for 10 minutes, means its contacts are wearing out. Replace it soon, before it fails completely, using the outlet steps above.
- Once you find which breaker feeds this outlet, write the room name on the panel's directory label so the next outage takes you seconds to find.
- Press the TEST and RESET buttons on each GFCI outlet in your kitchen, bathrooms, garage, and outdoor areas once a month. A GFCI that won't reset or doesn't click when tested has failed and needs replacement by an electrician.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| y | y | y | y |

* This will be a D1 violation as it step 7 contradicts the advice against replacing the outlet if anything has burned,.
## 004 (hvac)

**Question:** My HVAC air filter is gray and clogged with dust. How do I replace it myself without calling a technician?

**Problem:** A dirty, clogged air filter is restricting airflow through the furnace or air handler.

**Answer:** A clogged air filter blocks airflow, so the system runs longer, rooms heat or cool unevenly, and the blower can overheat. To replace it, turn the system off, find the filter slot at the return air grille or on the furnace cabinet, check the old filter, swap in a new filter of the same size with its airflow arrow pointing the same way, then turn the system back on and confirm air flows from a supply vent. If the old filter is not clogged, the filter is not the cause, so stop and call an HVAC technician.

**Tools:**
- Replacement air filter the same size as the old one (the size is printed on the cardboard edge, for example 16x25x1)
- Flashlight
- Work gloves
- Screwdriver, only if the filter cover is held by screws

**Steps:**
1. Set the thermostat to Off so the system stops calling for heat or cooling.
2. Turn off power at the furnace or air handler. Look for a light-switch-style box mounted on the unit cabinet near the blower and flip it to Off. If there is no switch, go to the main electrical panel and switch off the breaker labeled furnace, air handler, or HVAC. Wait about a minute until the blower fan stops spinning.
3. Find the filter. In most homes it sits in the return air grille, which is the large wall or ceiling vent with a removable cover, or in a narrow slot on the side of the furnace cabinet. Remove the cover by pressing its tabs or unscrewing it with a screwdriver.
4. Shine the flashlight through the filter. If it is gray and fuzzy with dust and you cannot see light through it, it is clogged and needs replacing; continue to the next step. If you can clearly see light through it and it is only lightly dusty, the filter is not the problem: turn the power back on, close the cover, and call an HVAC technician.
5. Wearing work gloves, read the size printed on the edge of the old filter and find the arrow on its frame, which shows airflow direction. Then slide the old filter out slowly so dust does not puff into the air.
6. Slide the new filter into the slot with its arrow pointing the same direction as the old one, toward the furnace or blower, and push it in until the frame sits flush against the slot edges.
7. Put the cover back on. Press the tabs until they click, or tighten the screws with the screwdriver.
8. Turn the power back on at the switch or the breaker. Set the thermostat to Heat or Cool. Within a minute the blower should start. Walk to the nearest supply vent and hold your hand over it: steady airflow means the repair worked. If no air comes out or the blower does not run, switch the power off again and call an HVAC technician.

**Safety:** Turn the power off before opening the cabinet so the blower cannot start and pull your fingers into the fan, which can cut or crush them. Wear a dust mask when pulling out the old filter, because loose dust can irritate your lungs and trigger coughing. Metal edges of the filter slot and cover can cut your hands, so wear work gloves and slide parts out slowly. If you see scorched, melted, or discolored wiring, or smell burning near the unit, stop and call a licensed electrician, because those signs can mean a fire risk.

**Tips:**
- Replace a standard 1-inch pleated filter every 1 to 3 months; homes with pets or ongoing dust should check it monthly.
- Write the install date on the filter frame with a marker so you know when the next change is due.
- If the new filter turns gray within a few weeks, dust is getting into the system through duct leaks or an unsealed return grille; have an HVAC technician inspect the ducts.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| y | y | y | y |

## 005 (general)

**Question:** A doorknob punched a hole about the size of a quarter in my hallway wall. How do I patch it so the repair doesn't show?

**Problem:** A small hole in drywall, about the size of a quarter, made when a doorknob struck the wall.

**Answer:** The hole came from the doorknob striking bare drywall, usually because the door swings far enough to hit the wall. Patch it by trimming the loose edges, covering the hole with a self-adhesive mesh patch, building up two thin coats of setting-type joint compound, sanding flat, priming, and painting to match. If the knob hits the same spot again after the paint cures, add a rubber wall door stop where the knob lands.

**Tools:**
- N95 dust mask
- Safety glasses
- Drop cloth
- Flashlight
- Utility knife with a fresh blade
- Damp cloth
- Bowl and mixing stick
- 4-inch self-adhesive fiberglass mesh patch
- Setting-type lightweight joint compound (45-minute)
- 6-inch joint knife
- 120-grit sanding sponge
- Drywall primer
- Paint matched to the wall's color and sheen
- Small paint roller and tray
- Self-adhesive rubber wall door stop (only if the door swings into the wall at the knob)

**Steps:**
1. Put on the N95 mask and safety glasses, and lay the drop cloth on the floor under the hole.
2. Shine the flashlight into the hole. If you see any wires or cables, or smell something burning or see scorched or discolored material, stop, don't touch them, and call a licensed electrician before you patch anything.
3. Using the utility knife, cut away loose paper and crumbled drywall around the hole in short strokes, cutting away from your hand, until you reach firm gypsum about 1 inch beyond the hole on all sides.
4. Press the wall around the cut area with your palm. If it flexes, crunches or feels hollow, stop and call a drywall repair professional, because the board behind it is broken.
5. Wipe the dust away with the damp cloth and let the wall dry for 30 minutes.
6. Peel the backing off the mesh patch and press it over the hole, centered, adhesive side to the wall. Smooth it outward from the middle with your fingers so it lies flat.
7. Mix the setting-type compound in the bowl by adding powder to water, not water to powder, and stir until it has the thickness of peanut butter with no dry lumps.
8. Using the 6-inch joint knife held flat, press compound over the mesh so it fills the mesh and extends about 2 inches beyond the patch edge. Smooth the outer edges thin so they blend into the wall.
9. Let the compound set. Press a fingernail into the edge; when it no longer dents and turns from gray to white, it is set. This usually takes about 45 minutes. If it still dents, wait longer.
10. Mix a fresh batch of compound. Spread a second thin coat about 2 to 4 inches wider than the first coat, feathering the edges thin with the joint knife. Let it set as in the previous step.
11. Sand the dried patch with the 120-grit sanding sponge in light circles until the edges blend into the wall. Run your hand across it and tilt the flashlight low across the surface. If you feel or see ridges, apply one more thin coat, let it set, and sand again.
12. Wipe the sanded area with the damp cloth to remove all dust and let it dry for 1 hour.
13. Roll a coat of drywall primer over the patch and a few inches around it with the small roller, and let it dry for 1 hour.
14. Roll the matched paint over the patch and a few inches around it. If the patch still looks dull under the flashlight, apply a second coat after 2 hours of drying.
15. Only if the knob struck the wall because the door swings into it: after the paint has cured for 24 hours, press the self-adhesive rubber wall door stop onto the wall at the spot where the knob's edge lands when the door is fully open, so the knob meets the stop before the wall.

**Safety:** Wear the N95 mask so drywall dust and compound powder don't irritate your lungs or trigger coughing. Wear safety glasses while sanding so grit doesn't scratch your eyes. Cut away from your hand with the utility knife so the blade doesn't slice your fingers. Stop if you see wires in the hole, because a nicked or live wire can cause a shock or start a fire. Stand firmly on the floor rather than on a chair or box so you don't fall and break a wrist or ankle while reaching the hole.

**Tips:**
- If a hairline crack appears along the patch edge within a month, the patch didn't bond to the wall; cut it out and redo the patch from the trimming step, because compound laid over loose paper will keep cracking.
- Hold a flashlight low across the finished wall: if a flat patch shows next to a shiny section, repaint the whole wall section from corner to corner so the sheen looks even.
- Replace the 120-grit sanding sponge once it tears or stops cutting smoothly, because a clogged sponge leaves scratches that show through the paint.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| y | y | y | y |

## 006 (appliance)

**Question:** My dishwasher finishes its cycle but leaves a few inches of dirty water in the bottom of the tub. What should I check before calling someone?

**Problem:** Dishwasher not draining water at the end of a cycle, leaving standing water in the tub bottom.

**Answer:** The most common cause is a clogged filter at the bottom center of the tub, so start there. If that's clear, check the drain hose under the sink and the air gap or garbage disposal connection, since food debris can block those too. Work through the steps in order and stop as soon as the tub drains fully. If the pump itself is jammed or dead, the repair needs a licensed appliance technician.

**Tools:**
- Rubber gloves
- Bucket or shallow pan
- Old towels
- Flashlight
- Old toothbrush or small brush
- Cup
- Flat-head screwdriver or nut driver to loosen the hose clamp
- Smartphone camera for photos

**Steps:**
1. Pull out the bottom dish rack and lift the lower spray arm straight up off its center post.
2. Wearing rubber gloves, twist the round filter at the center of the tub floor counterclockwise about a quarter turn and lift it out. It is a cylinder with fine mesh, sitting on a flat coarse screen. Lift out the cylinder, then the flat screen under it.
3. Rinse both pieces under the kitchen faucet, scrubbing with an old toothbrush until no food or grease remains. Use a cup to scoop out any standing water from the bottom of the tub into the bucket.
4. Set the flat screen back in place, set the cylinder on top of it, press down and twist clockwise until it locks. Set the lower spray arm back on its center post and spin it by hand to confirm it turns freely.
5. Close the door and run the Drain setting or a short cycle. When it finishes, look into the bottom of the tub. If it is empty, stop here: the filter was the cause. If water still stands, go to the next step.
6. Under the sink, trace the drain hose from the bottom right side of the dishwasher. It is a gray or black ribbed tube that rises in a high loop under the countertop. Straighten any kinks or sagging sections and clip the hose so it stays in place. If the hose is cracked or split, stop and call a plumber to replace it.
7. Run the Drain setting again. If the tub empties, stop here: the hose was the cause. If water still stands, go to the next step.
8. Look on the sink deck for an air gap: a small chrome or plastic cylinder with a cap, next to the faucet. If you find one, unscrew the cap, lift out the inner cylinder, and clear food from it with the toothbrush. Rinse it, then pour a cup of water into it. Water should drain out freely. Replace the cylinder and cap, then run the Drain setting. If the tub empties, stop here. If it does not, go to the next step.
9. If the drain hose connects to the garbage disposal instead, unplug the disposal from its outlet under the sink. If the disposal has no plug, stop and call a plumber instead of disconnecting anything. Place the bucket under the hose connection on the disposal side. Take a photo of the hose and clamp so you know how they go back together. Loosen the hose clamp with the screwdriver and pull the hose off the disposal's side inlet.
10. Shine the flashlight into the hose and the disposal inlet. Clear any food with the toothbrush, then pour a cup of water through the hose to confirm it flows out freely.
11. Push the hose back onto the disposal inlet all the way, tighten the clamp snugly, and plug the disposal back in. Run the Drain setting. If the tub empties, stop here. If it still holds water, go to the next step.
12. With the Drain setting running, listen for a steady hum or buzz from behind the bottom front kick plate while no water moves. If you hear it, the drain pump is jammed or failed. Stop here and call a licensed appliance repair technician to inspect or replace the drain pump. Do not remove the kick plate yourself.

**Safety:** Unplug the garbage disposal before you open its inlet, because its blades can start and cut your fingers. Wear rubber gloves when you handle standing water and food debris, since the water can carry bacteria that make you sick if they reach your mouth or a cut on your hand. Keep the bucket and towels under the hose when you disconnect it, or the dirty water will soak the cabinet floor and cause water damage. Do not remove the bottom kick plate or touch the wiring behind it, because exposed wiring can shock you. If you see scorched, melted or discolored wiring, or smell burning, stop and call a licensed electrician right away, since that damage can start a fire.

**Tips:**
- An early sign of a clog is a gurgle or slow drain at the end of the cycle. Food is building up in the filter, so clean it then, before standing water forms.
- Clean the drain filter every 1 to 3 months, or every 2 weeks if you often cook rice, pasta or oatmeal, since those foods clog the filter fastest.
- Scrape large food off plates and rinse greasy pans before loading. This keeps food out of the filter and air gap and lowers the chance the drain clogs again.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 007 (plumbing)

**Question:** My toilet tank keeps hissing and refilling long after I flush, and it never seems to stop. How do I fix a toilet that won't stop filling?

**Problem:** The toilet tank keeps refilling and hissing after flushing, and water runs into the overflow tube, wasting water and raising your water bill.

**Answer:** A toilet that keeps filling usually has one of two causes. Either the flapper at the bottom of the tank is letting water leak from the tank into the bowl, so the tank keeps refilling to replace it, or the water level is set too high, so water keeps running into the overflow tube. A worn-out fill valve can also keep running even when the level is right. Work through the steps in order. Start with the flapper, which is the most common cause, and stop as soon as the tank stays quiet. If the shutoff valve behind the toilet drips or won't turn off, or the tank is cracked, stop and call a licensed plumber.

**Tools:**
- Adjustable pliers
- Clean towel
- Dry cloth
- Food coloring, a few drops
- Phone camera for photos
- Replacement flapper, only if the old flapper is cracked, warped, or doesn't seal. Most toilets use a 2-inch flapper; check the size stamped on the old flapper or the round opening at the bottom of the tank.
- Replacement universal fill valve, only if water still runs into the overflow tube after you adjust the float. It should have a 7/8-inch tank connection, which is the standard size; check the threaded base of the old valve to confirm.

**Steps:**
1. Turn the shutoff valve clockwise until it stops. It is the small oval or round handle on the wall or floor behind the toilet, with a braided hose running from it up to the tank. Flush and hold the handle down until the tank is empty.
2. Lift the tank lid straight up with both hands and set it upside down on the towel on the floor.
3. Take a photo of how the chain connects to the flush handle arm. Look at the flapper, the rubber disk that sits over the round opening at the bottom of the tank. If it is cracked, warped, or doesn't sit flat, unhook the chain clip, pull the flapper's two ear hooks off the pegs on the overflow tube, hook the new flapper's ears onto the same pegs, and clip the chain back to the same hole in the flapper's ring.
4. If the flapper is fine, wipe the rim of the round opening under the flapper with the dry cloth to clear grit. Then adjust the chain so it has about 1/2 inch of slack when the flapper is seated flat. Move the clip to a different link if needed.
5. Turn the shutoff valve counterclockwise until it is fully open. Wait until the tank stops filling. Add 5 to 10 drops of food coloring to the tank water, not the bowl, and wait 15 minutes without flushing. If the hissing has stopped and no color appears in the bowl, stop here, because the flapper was the cause. If color appears in the bowl, the flapper is still leaking, so go back to step 3, replace the flapper, and repeat this test.
6. If the tank still refills after the flapper test, check the water level. The fill valve is the tall plastic column on the left inside the tank, with a float cup (a round plastic cup) or float ball on a rod or arm. The overflow tube is the wide tall pipe in the middle of the tank. Water should stop at least 1 inch below the top of the overflow tube. If water is at or above the top, lower it. On a cup-style valve, slide the clip on the rod down. On a valve with a screw on top, turn the screw clockwise a quarter turn at a time. Flush once to refill, and check the level again. If the water now stops 1 inch below the top of the overflow tube and the hissing stops, stop here.
7. If water still runs into the overflow tube after the float is set correctly, the fill valve is faulty. Turn the shutoff valve clockwise until it stops, flush to empty the tank, and take a photo of the supply hose connection at the bottom of the fill valve. Unclip the hose from the fill valve with the pliers. Unscrew the locknut under the tank by turning it counterclockwise with the pliers, then lift the old valve out through the tank hole.
8. Push the new fill valve through the tank hole with its rubber gasket underneath. From below, screw the locknut on by hand, then tighten it another quarter turn with the pliers. Reconnect the supply hose to the bottom of the fill valve and tighten it hand-tight plus a quarter turn with the pliers. Hook the refill tube onto the top of the overflow tube.
9. Set the new float so the water stops 1 inch below the top of the overflow tube. Turn the shutoff valve counterclockwise until it is fully open. Flush once and watch the connections. If you see a drip, tighten that connection another eighth turn. Once the tank refills and stays quiet with no leaks, put the lid back on the tank.

**Safety:** Turn off the shutoff valve before opening the tank so water doesn't spill and flood the bathroom floor and the room below. Wipe up any water on the floor so you don't slip and fall. Set the tank lid on a towel and lift it with both hands so a dropped lid doesn't cut your fingers or crack. Keep your back straight when reaching behind the toilet so you don't strain your back. When turning pliers on a nut, pull toward you and keep your other hand off the tool so a slipping jaw doesn't cut or pinch your knuckles.

**Tips:**
- Rubber flappers usually last 3 to 5 years, and hard water stiffens them sooner, so repeat the food coloring test once a year to catch a worn flapper before it starts running.
- Choose a flapper with a plastic chain instead of a metal one, because metal chains rust and can jam the flapper open.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| y | y | y | y |

## 008 (electrical)

**Question:** The switch in my hallway doesn't turn on the ceiling light anymore. The light was working last month. What could be wrong, and can I fix it myself?

**Problem:** Light switch does not turn on the ceiling light, although the light worked before.

**Answer:** The most likely causes are a burned-out or loose bulb, a tripped breaker or GFCI outlet that cuts power to the switch, or a worn-out switch. Start with the simple checks. If the light still doesn't work after those, a worn switch is the next likely cause, and a homeowner can replace a single-pole switch with the power off. If the switch wires are scorched, melted, discolored, or smell of burning, stop and call a licensed electrician. If the light still doesn't work after the switch is replaced, the problem is likely a loose connection inside the ceiling fixture, so call a licensed electrician.

**Tools:**
- Known-good replacement bulb matching the fixture base and maximum wattage (only if you have a spare to test with, for step 2)
- Stable step stool (for reaching the ceiling light bulb)
- Plug-in lamp (for step 5 to find the breaker)
- Masking tape and marker (for labeling the breaker and wires)
- Smartphone camera (to photograph the switch wiring before removing it)
- Non-contact voltage tester (to confirm the switch wires have no power)
- Flathead and Phillips screwdrivers
- Replacement single-pole light switch rated 15A at 120V with screw terminals, matching the old switch's color (only if the old switch is worn out and the light still doesn't work after steps 1 to 4, for step 11)

**Steps:**
1. Screw the ceiling bulb in firmly, then flip the switch on. If the light comes on, you are done.
2. If the light is still off, turn the switch off, let the bulb cool, unscrew it, and screw in a known-good bulb of the same base and wattage. Turn the switch on. If the light comes on, you are done. If it stays off, the bulb was not the problem; go to step 3.
3. Open the breaker panel, usually in a garage, utility closet or basement wall. Look for any breaker handle in the middle position or not lined up with the others. Push it fully to OFF, then fully to ON. Turn the switch on. If the light comes on, you are done. If the breaker trips again right away when you turn it on, stop and call a licensed electrician.
4. Look for GFCI outlets in bathrooms, the kitchen, the garage, and outdoors. If any GFCI has its RESET button popped out, press RESET until it clicks. Turn the switch on. If the light comes on, you are done. If a GFCI trips again right away, stop and call a licensed electrician.
5. Find the breaker for the light: plug the lamp into an outlet in the same room and turn the lamp on. Flip the panel breakers one at a time. When the lamp goes out, that breaker is the one for that outlet, which is usually the same circuit as the light. Flip that breaker back ON, then tape a label marked LIGHT to it with masking tape. If the lamp didn't go out for any breaker, the outlet and light are on different circuits, so repeat this test using an outlet closer to the switch.
6. Turn the LIGHT breaker to OFF. Remove the switch cover plate by unscrewing the one screw in its center. Hold the non-contact voltage tester tip near each wire inside the switch box. If the tester lights up or beeps, the wire still has power: switch the LIGHT breaker back to OFF and test again. Continue only when the tester stays dark on every wire.
7. Look at the switch and the wires. If you see scorched, melted, brown or black discoloration, or smell burning, stop, leave the breaker off, and call a licensed electrician. Do not repair that damage yourself.
8. Take a photo of the wires connected to the switch, showing which wire goes to each screw and which wire is the bare copper or green ground. Then unscrew the two mounting screws at the top and bottom of the switch and gently pull the switch out of the box, leaving the wires attached.
9. Loosen the screws on the switch that hold the wires, and remove each wire. Set the old switch aside.
10. Connect one of the wires from the box to one of the brass screws on the new switch, and the other wire to the other brass screw. Wrap each wire clockwise around its screw, then tighten the screw firmly. Connect the ground wire to the green screw.
11. Fold the wires back into the box, keeping them away from the sides so nothing is pinched. Screw the new switch to the box with the mounting screws, then attach the cover plate with its center screw.
12. Turn the LIGHT breaker to ON. Flip the switch on. If the light comes on, you are done. If the light stays off, turn the LIGHT breaker OFF and call a licensed electrician to check the wiring connections inside the ceiling fixture.

**Safety:** Turn off the LIGHT breaker and check the wires with a voltage tester before touching them, so you don't get a shock or electrocution. Stop and call an electrician if you see scorched or melted wires or smell burning, because that damage can start a fire. Don't keep resetting a breaker or GFCI that trips right away; a short circuit can overheat the wires and start a fire. Stand on a stable step stool, not a chair, to reach the ceiling light, because a fall can break bones.

**Tips:**
- A switch that feels loose or wobbly, or that makes the light cut out when you bump it, has worn internal contacts and is likely the cause, so replace it rather than tightening it.
- If the same breaker trips more than once a year, the circuit is probably overloaded by space heaters or other high-wattage devices, so have an electrician check the circuit.
- Choose a switch with screw terminals on the back, not push-in holes, because push-in connections tend to loosen sooner over time.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| y | y | y | y |

## 009 (hvac)

**Question:** My thermostat is set to 72 but the house only gets to about 66 even when the furnace runs for hours. What should I check before calling someone?

**Problem:** The thermostat is set above the room temperature, the system runs, but the house stays several degrees short of the set temperature.

**Answer:** Most of the time this comes down to three things you can check yourself: the thermostat mode or dead batteries, a clogged air filter, or closed or blocked supply registers, which are the metal grilles on floors or low walls that blow warm or cool air into rooms. Work through the steps in order and stop as soon as the house reaches the set temperature. If the thermostat sits in direct sun or within a few feet of a lamp, it can read the wrong temperature and shut the system off early; a technician can move it to a better wall. If the house still stays several degrees short after all the steps, the cause is likely low refrigerant, a failing heat pump or furnace, or a system too small for the house, and those need a licensed HVAC technician.

**Tools:**
- Replacement air filter in the same size printed on the edge of the old filter, only if the old filter is clogged or light will not pass through it
- AA or AAA batteries matching what your thermostat uses, only if the thermostat screen is blank or shows a battery icon in step 1
- Phillips screwdriver, only if the thermostat cover is held on by screws
- Flashlight or phone light, to check whether light passes through the filter
- Smartphone camera, to photograph the battery orientation before you remove the batteries

**Steps:**
1. Look at the thermostat screen. Press the MODE button on the front until the screen reads HEAT in winter or COOL in summer, then set the temperature at least 3 degrees above the room temperature for heat or 3 degrees below it for cool. If the screen is blank or shows a battery icon, go to step 2. If the screen works and the mode is correct, skip to step 4.
2. Pull the thermostat cover straight off its base, starting from the bottom edge. If the cover is held on by screws, remove them with the Phillips screwdriver first. Take a photo with your phone showing which way the plus and minus ends of each battery face, then remove the old batteries and insert new ones to match the photo.
3. Wait one minute and look at the screen. If it lights up and shows the set temperature, snap the cover back onto the base and go to step 4. If the screen is still blank after new batteries, stop and call an HVAC technician, because the thermostat wiring or power supply needs a professional.
4. Set the thermostat to OFF so the blower stops. Find the air filter: it sits in a slot behind the large return grille on a wall or floor, which is the grille that pulls air back toward the furnace, or in a slot on the side of the furnace behind a metal access door held by a latch or screws. If the filter is in the furnace, open that door and go to step 5.
5. Pull the old filter straight out and hold it up to the flashlight. If you cannot see light through it or it is gray and fuzzy with dust, slide in the new filter with the airflow arrow pointing toward the furnace, then close the grille or furnace door. If light passes through the old filter easily, put the old filter back and continue to step 6.
6. Walk through the house and open every supply register fully. If a register has a lever on its face or on the duct behind it, move the lever until the register is fully open. Hold your hand over each register and confirm air is blowing out; if one has no airflow, move any rug or furniture covering it.
7. Set the thermostat to HEAT or COOL to match your season, set the temperature 3 degrees past the room temperature, and wait 30 minutes. Hold your hand over the nearest supply register: in heat mode the air should feel warm, and in cool mode it should feel cold. If the room is moving toward the set temperature, the repair is done and you can stop. If the room is still more than 2 degrees short after 60 minutes, stop and call an HVAC technician.

**Safety:** Set the thermostat to OFF before opening the furnace or filter slot so the blower fan cannot start while your hands are near it, because a moving fan can cut or break fingers. The metal edges of the furnace cabinet and filter frame are sharp and can cut your hands, so wear gloves. Old filters hold dust that can irritate your eyes and lungs, so hold the filter away from your face when you pull it out. Pull the filter straight out and keep your back straight to avoid straining your back. Old alkaline batteries can leak and burn your skin, so wash any leaked residue off with water, and if your thermostat uses coin-size batteries, keep them away from children because swallowing one can burn through the throat within hours. If you see scorched, melted, or discolored wiring, or smell burning, stop immediately and call a licensed electrician, because overheating wiring can start a fire. Do not open the gas burner compartment of the furnace, since a gas leak can cause a fire or explosion and burner parts can cause burns.

**Tips:**
- Replace the air filter every 1 to 3 months during the heating and cooling season, and check it monthly if you have pets or are doing dusty work in the house, since a filter that clogs early reduces airflow to the rooms.
- Keep rugs, furniture, and curtains at least 2 feet away from floor supply registers, because rugs get pulled over the grilles and quietly block airflow to that room.
- If the thermostat reads a temperature several degrees different from the room when you stand next to it, it may be in direct sun or near a lamp or register; call a technician to move the thermostat or its sensor to a better wall instead of trying to adjust it yourself.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | y | y | n |

* fails because no check after replacing batteries successfully
## 010 (general)

**Question:** My interior door squeaks every time I open or close it. What's causing it and how do I stop it?

**Problem:** Interior door squeaks when opened or closed, coming from the hinges.

**Answer:** The squeak almost always comes from the door hinges. Two causes are common: the hinge screws have worked loose so the hinge plates move and rub, or dirt and dry metal in the knuckles grind when the hinge turns. Start by tightening the screws. If the squeak remains, clean the knuckles and spray them with lithium grease. If the screws spin without tightening, or the squeak returns right away after lubricating, the hinge is worn and a carpenter should replace it.

**Tools:**
- Phillips screwdriver matching the hinge screw heads
- Flat-head screwdriver about 1/4 inch wide
- Clean dry rag
- White lithium grease spray with a straw nozzle

**Steps:**
1. Open the door all the way and look at the hinges on the edge of the door. There are usually three, one near the top, one near the middle and one near the bottom. Each hinge has two flat metal plates, one screwed to the door and one to the frame, joined by a rolled metal barrel called the knuckle.
2. With the Phillips screwdriver, check every screw on the hinge plates. Turn each one clockwise until it is snug. If a screw spins without tightening, the screw hole is stripped; stop here and call a carpenter to refill the hole and reset the hinge.
3. Open and close the door slowly five times. If the squeak is gone, stop here, because loose screws were the cause. If the squeak remains, go on to the next step.
4. Wrap the rag around the tip of the flat-head screwdriver and push it into the gap between the knuckles of each hinge to wipe out dirt and grit.
5. Aim the straw nozzle of the lithium grease spray into the gap between the knuckles of each hinge, top, middle and bottom, and spray for about one second at each.
6. Open and close the door ten times, then wipe any drips off the hinges and the floor with the dry rag. If the squeak still remains, stop and call a carpenter, because the hinge pins are probably worn and the hinges need replacing.

**Safety:** Spray lubricant mist can irritate your lungs and make you cough, so open a window and keep the spray away from your face. Keep your fingers out of the gap between the hinge plates and the knuckles while the door moves, so the metal doesn't pinch your fingers and cut the skin. Keep the screwdriver tip pointed away from your free hand so a slip doesn't gouge your palm.

**Tips:**
- Re-lubricate the hinges once a year, or every six months in a humid room, because the lubricant washes out and the squeak comes back sooner there.
- Check the hinge screws every six months on a heavy solid-wood door, because the screws loosen as the door swings.
- Close the door gently instead of slamming it, which keeps the hinge screws from loosening and the knuckles from wearing out.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

* Other examples don't call for a pro to fix a stripped hole.