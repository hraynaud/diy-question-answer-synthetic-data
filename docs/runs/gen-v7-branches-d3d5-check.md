# B6 hand-check: D3–D5 on 10 items (`gen-v7-branches`)

Two items per category, the first two valid items in each (049 was cut off by the token limit
and dropped at the gate). Judge output not shown. For each item, mark D3 tool realism, D4 scope
appropriateness (D-018 for overheated wiring), D5 context clarity as pass or fail. Also mark
D-015's check-after-fix rule (judge v11 can't score it): where the answer names causes that can
each explain the problem alone, is each fix followed by a check of the symptom and a stop,
before any fix for the next cause? Mark n/a if the item names only one cause.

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

**Question:** My refrigerator runs and the light is on, but food is getting warm and the thermometer reads 48°F. What should I check before calling a repair service?

**Problem:** Refrigerator not cooling properly: the fridge runs but the food compartment stays warm

**Answer:** Most warm-running fridges come from one of three causes you can check yourself: a temperature setting that is too warm or a blocked cold-air vent, dust-clogged condenser coils, or a door gasket that lets warm air in. Work through them in that order, and wait 24 hours after each fix before judging the result. If the fridge still reads above 40°F (4°C) after all three, the freezer fan or the sealed cooling system has failed, and a licensed appliance repair technician needs to diagnose and repair it.

**Tools:**
- Appliance thermometer
- Flashlight
- Phillips screwdriver
- Vacuum cleaner with brush attachment
- Stiff coil brush or nylon bottle brush
- Bucket of warm water
- Mild dish soap
- Clean dry cloth
- Dollar bill
- Work gloves

**Steps:**
1. Find the temperature control inside the fridge, usually a dial or touch panel on the upper back wall of the food compartment. Set the fridge to 37°F (3°C) and the freezer to 0°F (-18°C).
2. Place the appliance thermometer on a middle shelf of the fridge. Move any food away from the cold-air vent, the grille on the back wall of the fridge compartment.
3. Wait 24 hours, then read the thermometer. If it reads 40°F (4°C) or lower, the repair is finished. Otherwise, go on to the next step.
4. Unplug the fridge from the wall outlet. Have a helper pull it straight out from the wall far enough to reach the back and bottom. Use the Phillips screwdriver to remove the screws holding the lower front grille (the kick plate), or pull the kick plate off if it snaps on. Use the flashlight to find the coils: a flat grid of black or gray tubing with thin metal fins, behind the kick plate at the bottom.
5. Vacuum the coils with the brush attachment, then brush the fins with the stiff coil brush until no gray dust comes off. Vacuum the floor under the fridge.
6. Snap or screw the kick plate back on, slide the fridge back against the wall, plug it in, and wait 24 hours. Read the thermometer. If it reads 40°F (4°C) or lower, the repair is finished. Otherwise, go on to the next step.
7. Test the door seal: with the fridge plugged in, close the fridge door on a dollar bill at the top, bottom, hinge side and latch side, then pull the bill gently. If the bill slides out at any spot, wipe the rubber gasket around the door with warm water and dish soap, dry it with the clean cloth, and repeat the test at each spot. If the bill still slides out at any spot, the gasket is torn, hardened or out of position, so stop and call a licensed appliance repair technician to replace the door gasket. If the bill held at every spot, wait 24 hours and read the thermometer. If it reads 40°F (4°C) or lower, the repair is finished. Otherwise, go on to the next step.
8. Check the freezer fan: open the freezer door and find the fan, a small fan behind a plastic cover on the back wall of the freezer. With the door closed, listen for a steady hum or whirl; a fan that makes no sound has failed. Whether the fan runs or not, the fridge is still warm, so stop and call a licensed appliance repair technician to test and replace the fan motor or repair the sealed cooling system.

**Safety:** Unplug the fridge before reaching behind or under it, so you don't get a shock from the wiring. Have a helper pull the fridge out, because a fridge can tip and crush your toes or strain your back if you lift it alone. Wear work gloves when you brush the coils, because the thin metal fins can slice your fingers and cause cuts. Don't pry, bend or poke the thin metal tubing at the back, because a leak of refrigerant can freeze skin and eyes and cause frostbite. Keep the vacuum dry and away from any water, because water near electrical parts can cause electrocution. Keep your hands away from the freezer fan blades while the fridge is plugged in, so the blades don't cut your fingers.

**Tips:**
- Vacuum the condenser coils every 3 months if you have pets or carpet nearby, and every 6 months otherwise, since pet hair and dust are what clog them.
- Door gaskets usually last 5 to 10 years; a gasket that feels stiff or sticky, or that cracks when bent, is past its life even if the bill test passes.
- When you call the technician, write down the thermometer readings from before and after each 24-hour wait so they can tell whether the fridge or freezer is failing.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 002 (plumbing)

**Question:** My kitchen sink takes about a minute to drain after I wash dishes or run the water. How can I clear it myself?

**Problem:** Slow-draining kitchen sink caused by hair, food and grease buildup in the strainer and P-trap, or a clog in the drain line past the trap.

**Answer:** Slow drainage at a kitchen sink usually comes from hair, food and grease building up in the strainer basket and in the P-trap, the curved pipe directly below the sink drain. Clear the drain opening first, then take the P-trap apart and clean it, which needs only basic tools. If the sink still drains slowly after the trap is clean, the clog is farther down the drain line in the wall, and a licensed plumber needs to clear it with a drain machine.

**Tools:**
- Rubber gloves
- Old towels
- Bucket to catch water from the trap
- Trash bag for debris
- Bent wire hanger
- Slip-joint pliers
- Small bottle brush
- Smartphone camera

**Steps:**
1. Put on the rubber gloves, spread old towels on the cabinet floor under the sink, and set the bucket and trash bag where you can reach them. If you have a garbage disposal, unplug its cord from the outlet under the sink so it cannot start while your hands are near it. If you have no disposal, skip the unplugging.
2. Pull visible hair, food and grease out of the drain opening and the strainer basket, the metal cup in the sink's drain hole, using gloved fingers and the bent wire hanger, and drop everything into the trash bag. Then push the pop-up stopper, the plug in the drain hole, down until it stays closed, fill the basin with 2 inches of cold water, push the stopper again to open it, and time how long the water takes to drain. If the water is gone within about 15 seconds, plug the disposal back in if you unplugged it, and the repair is finished. If it takes longer, go on to the next step.
3. Take a photo with your smartphone of the P-trap and of the order of its washers and slip nuts so you can put them back the same way. Set the bucket under the P-trap, the U-shaped pipe below the sink drain with a plastic slip nut on each end.
4. Loosen the two slip nuts on the P-trap by turning them counterclockwise by hand. If a nut will not turn by hand, use the slip-joint pliers to turn it gently a quarter turn at a time, and stop as soon as it loosens.
5. Pull the P-trap off both pipe ends so the water inside drains into the bucket, then empty the bucket. Scrape the slimy sludge out of the inside of the bend with the small bottle brush and your gloved fingers, then rinse the trap under the cold tap until the inside is clear.
6. Check the trap for cracks and holes. If the trap is cracked or has holes, stop and call a licensed plumber to replace it. If it is not cracked, go on to the next step.
7. Put the washers and slip nuts back on the pipe ends in the order shown in your photo, fit the P-trap back onto both pipe ends, hand-tighten both slip nuts, then turn each one about a quarter turn with the pliers.
8. Run the cold tap at full flow for one minute and check every slip nut and the joint where the trap meets the pipe going into the wall, using a dry paper towel. If a joint is wet, tighten that nut about an eighth of a turn, run the water again and check it. If it is still wet after that, stop and call a licensed plumber, because the washer is likely damaged. If every joint stayed dry, go on to the next step.
9. Fill the basin with 2 inches of cold water, push the stopper down to close it, then push it again to open it and time how long the water takes to drain. If the water is gone within about 15 seconds, plug the disposal back in if you unplugged it, and the repair is finished. If it still takes longer, stop and call a licensed plumber. The clog is probably in the drain line in the wall or in the vent pipe, and a plumber can clear it with a drain machine.

**Safety:** Wear rubber gloves because standing drain water carries germs that can cause infections in cuts or scrapes on your hands. Unplug the garbage disposal so it cannot start and cut or crush your fingers while you reach into the sink. Set the bucket and towels under the trap before loosening it so spilled water does not soak the cabinet floor and cause water damage. Kneel on a folded towel and keep your back straight while you work under the sink so you do not strain your back. Use gentle pliers pressure on the slip nuts so the pliers do not slip and scrape your knuckles on the pipe. Do not pour chemical drain cleaner into the drain, because it can splash into your eyes and burn your skin, and it can give off toxic fumes when it mixes with standing water. An open drain pipe gives off sewer gas that can cause headaches and nausea, so keep the room ventilated and step out for fresh air if you feel dizzy.

**Tips:**
- Empty the strainer basket of hair and food scraps every few days, since hair and grease are what slowly build up in the trap and bring the slow drain back.
- Pour cooking grease into a sealed jar and throw the jar in the trash instead of the sink, because grease hardens in the P-trap and will slow the drain again.
- Wipe greasy pans and plates with a paper towel before washing them, so less grease reaches the P-trap where it sticks to the inside of the bend.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 003 (electrical)

**Question:** The outlet in my living room stopped working completely. Nothing plugged into it has power, and the outlet shows no light or buttons. What's wrong and how do I fix it?

**Problem:** Electrical outlet has no power at all. Plugs in it do not work and the outlet itself is dead.

**Answer:** A completely dead outlet usually comes from one of four things: a tripped GFCI outlet elsewhere on the same circuit, a tripped breaker, a loose wire on the outlet's screw terminals, or a failed outlet. Work through the steps in order. Many cases end at the first or second check, and the wire fix needs only a screwdriver. The outlet replacement is needed only if the old outlet has failed.

**Tools:**
- Flathead and Phillips screwdrivers
- Non-contact voltage tester
- Working table lamp
- Masking tape and a marker
- Smartphone camera
- Replacement 15-amp tamper-resistant duplex outlet (only if the lamp still does not light after the outlet is reinstalled)

**Steps:**
1. Look at the outlet face for small TEST and RESET buttons. If it has them, press RESET firmly until it clicks, plug the lamp into the dead outlet, and switch the lamp on. If the lamp lights, the repair is finished. If RESET pops back out right away, stop and call a licensed electrician, because something on that circuit is shorting. Otherwise, go on to the next step.
2. Look for other GFCI outlets that could be cutting power to this one. They have TEST and RESET buttons and are usually in bathrooms, kitchens, garages, basements, or outdoors. Press RESET on any that have popped out, then plug the lamp into the dead outlet and switch it on. If the lamp lights, the repair is finished. If a RESET pops back out right away, stop and call a licensed electrician. Otherwise, go on to the next step.
3. Open the electrical panel, usually in a garage, basement, or hall closet. Look for a breaker handle sitting in the middle position between ON and OFF, which means it has tripped. If you find one, push it fully to OFF, then firmly to ON, and plug the lamp into the dead outlet and switch it on. If the lamp lights, the repair is finished. If the breaker trips again right away, stop and call a licensed electrician. If the lamp still does not light, or no breaker is in the middle position, go on to the next step.
4. Find which breaker feeds this outlet. Plug the lamp into a working outlet in the same room, or in the nearest room if there is none, and switch it on. Push breakers to OFF one at a time, watching the lamp. When the lamp goes out, push that breaker back to ON, put a strip of masking tape on it, and write the room name on the tape. Then confirm the lamp lights again. If no breaker turns the lamp off, stop and call a licensed electrician.
5. Push the marked breaker fully to OFF. Touch the non-contact voltage tester to each slot of the dead outlet and to the outlet face. If it beeps or lights, power is still reaching the outlet, so stop and call a licensed electrician. If it stays silent, go on to the next step.
6. Unscrew the cover plate and the two screws that hold the outlet to the box, then pull the outlet out gently. Before touching any wire, take a photo of the wires and outlet. Put masking tape on each wire and write where it goes: the black wire on the brass screw, the white wire on the silver screw, and the bare or green wire on the green screw.
7. Look at the wires and terminal screws. If any insulation is melted, scorched, brown, or discolored, or you smell burning, stop and call a licensed electrician and do not reconnect anything. Otherwise, tug each wire gently. If a wire moves or pulls out, loosen its terminal screw, straighten the wire end, wrap it clockwise around the screw, and tighten the screw until the wire no longer moves when tugged. Make sure no bare copper shows outside the screw. If every wire is tight, go on to the next step.
8. Push the outlet back into the box, folding the wires in carefully. Fasten it with its two screws, screw the cover plate back on, and remove the tape. Push the marked breaker to ON, plug the lamp into the outlet, and switch it on. If the lamp lights, the repair is finished. If the lamp still does not light, go on to the next step.
9. Push the marked breaker to OFF and confirm with the voltage tester that the outlet slots are silent. Unscrew the cover plate and outlet screws, pull the outlet out, and loosen each terminal screw. Using your photo and the tape labels, attach each wire to the same screw on the new 15-amp tamper-resistant outlet: black to brass, white to silver, and bare or green to green. Tighten each screw until the wire does not move, fold the wires into the box, and fasten the outlet and cover plate. Push the breaker to ON and plug the lamp in. If the lamp lights, the repair is finished. If it still does not light, stop and call a licensed electrician, because the fault is in the wiring behind the outlet.

**Safety:** Turn the breaker off and confirm with a voltage tester before touching any wire, so you don't get a shock or electrocution. Stand on a stable stepladder and hold its frame with one hand when reaching the panel or a high outlet, so you don't fall and break a bone. Touch only the breaker handles in the panel and keep your fingers off the metal bars behind them, so you don't get burns or electrocution. Tighten terminal screws only until each wire is snug, because a loose connection can overheat and start a fire inside the wall. Wear work gloves when pulling the outlet from the box, because wire ends and sharp box edges can cut your fingers. If you see melted, scorched, or discolored insulation or smell burning, stop, because overheated wire can start a fire, and call a licensed electrician instead of working on it.

**Tips:**
- Press the TEST button on each GFCI outlet once a month. If the outlet does not click off when TEST is pressed, or will not click back on after RESET, the GFCI has failed. Stop and have a licensed electrician replace it.
- If this outlet goes dead again within a few months, or its faceplate feels warm, a terminal connection is probably loosening from repeated heating and cooling. Stop using the outlet and have a licensed electrician inspect it.
- If the same breaker trips more than once a year, the circuit is likely overloaded by high-wattage appliances such as space heaters or hair dryers. Move those to outlets on other circuits, and if the trips continue, have an electrician add a circuit.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

Note: step 5 tests the dead outlet's slots, not the wires; a live feed could be missed only if step 4 marked the wrong breaker (rare).

## 004 (hvac)

**Question:** My furnace air feels weak and the filter looks gray and dusty. How do I replace the air filter myself?

**Problem:** A dirty air filter in the return air duct is blocking airflow, so the furnace or air handler moves less air and the vents blow weak warm or cool air.

**Answer:** Turn off the furnace power, pull the dirty filter out of its slot, vacuum the empty slot, slide in a new filter of the same size with the airflow arrow pointing toward the furnace, then turn the power back on. If airflow at the vents is still weak after the new filter is in, turn the system off and call a licensed HVAC technician, because the filter was not the cause.

**Tools:**
- Replacement air filter in the exact size printed on the old filter frame, such as 16 x 25 x 1 inch
- Vacuum cleaner with a brush attachment
- Screwdriver, only if a return grille is screwed over the filter slot
- Flashlight
- Phone camera to photograph the old filter's arrow
- Work gloves to protect your fingers from sharp metal duct edges
- Stable step stool, only if the filter slot is overhead

**Steps:**
1. Read the size printed on the old filter's frame, such as 16 x 25 x 1 inch, and confirm the replacement you bought has the same size.
2. Set the thermostat to Fan so the blower runs, which you will use to confirm the power is off later.
3. Turn off the furnace power: flip the service switch, a small box or toggle on the wall beside the furnace, to OFF. If there is no service switch, flip the breakers in the main electrical panel one at a time until the furnace blower stops, then leave that breaker off.
4. Confirm the power is off: the blower inside the furnace stops and stays quiet, and the furnace control panel light goes dark.
5. Take a photo of the old filter's frame so you can see which way the airflow arrow points.
6. Find the filter slot: it is on the large return air duct near the furnace, or behind a grille on a wall or ceiling. If a grille covers it, unscrew the grille, lift it off, and keep the screws in your hand.
7. Pull the old filter straight out of the slot, keeping it level so the dust stays inside the filter.
8. Vacuum the empty slot and the nearby duct opening with the brush attachment to remove loose dust.
9. Slide the new filter into the slot with the arrow pointing toward the furnace, matching your photo. If it will not slide in or leaves gaps around the edges, the size is wrong; exchange it for the size printed on the old frame before continuing.
10. If you removed a grille, screw it back on with the same screws.
11. Turn the furnace power back on at the service switch, or turn the breaker back on.
12. Set the thermostat back to its previous heat or cool setting and let the system run for 10 minutes.
13. Hold your hand over a supply vent: if warm or cool air blows steadily, the repair is finished. If the airflow is still weak, set the thermostat to Off and call a licensed HVAC technician.

**Safety:** Turn off the furnace power so the blower cannot start and shock you while your fingers are in the filter slot. Stand on a stable step stool or ladder if the slot is overhead, so you do not fall and break a bone. Lift the filter with your legs, not your back, so you do not strain your back. Wear work gloves because the metal edges of the duct and filter frame can cut your fingers. Wear a dust mask while vacuuming so fine dust does not irritate your lungs and set off coughing.

**Tips:**
- Check the filter once a month and replace it every 1 to 3 months, or sooner if you have pets or the system runs heavily during summer or winter.
- Buy a pleated filter rated MERV 8 to 11, because ratings above that can restrict airflow in many home systems and make the blower work harder.
- An early sign the filter is clogging again is dust collecting on furniture near the return grille or a whistling sound at the grille.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | n/a |

## 005 (general)

**Question:** A doorknob hit the wall and left a hole about 2 inches across. How do I patch it so the spot doesn't show after painting?

**Problem:** A hole about 2 inches across in drywall at doorknob height, made when the knob struck the wall, with torn paper at the edges.

**Answer:** For a hole this size, cover it with a self-adhesive mesh patch, build up two thin coats of lightweight joint compound, sand it flush, prime it, and paint the wall section to match. Cut away any loose paper and crumbled gypsum first. If you find wiring or a broken wood stud inside the hole, stop and call a licensed electrician or carpenter instead of continuing.

**Tools:**
- Utility knife
- Self-adhesive fiberglass mesh patch, at least 4 inches square
- Lightweight all-purpose joint compound
- 4-inch flexible putty knife
- 120-grit sanding sponge
- Water-based stain-blocking primer
- Paint matching the wall color and sheen
- Paintbrush and roller with tray
- N95 dust mask
- Safety glasses
- Drop cloth
- Flashlight
- Dry cloth

**Steps:**
1. Put on the N95 mask and safety glasses, then spread the drop cloth on the floor under the hole.
2. Use the utility knife to trim away torn paper and crumbled gypsum around the hole until the edge is firm and doesn't crumble when pressed. Cut toward the hole's center, keeping your other hand behind the blade so a slip can't cut your fingers.
3. Shine the flashlight into the hole. If you see wires, a cut into a live wire can cause a shock or fire, so stop and call a licensed electrician. If you see a split or broken wood stud, stop and call a carpenter. If you see neither, go on to the next step.
4. Peel the backing off the mesh patch and press it over the hole with the sticky side on the wall, centered so it overlaps the edge by about 1 inch on every side. Smooth it from the center outward with the putty knife. If any corner lifts, press it again until it stays flat.
5. Spread a thin coat of joint compound over the mesh with the putty knife held at a low angle, so the weave shows through and the edges are feathered about 2 inches past the patch. Let it dry for 1 hour. It is dry when it turns white and a fingernail can't dent it. If it is still gray or soft, wait another hour.
6. Spread a second thin coat over the first, feathering it wider than the first coat. Let it dry for 4 hours. If the surface still looks lower than the wall when you hold the flashlight flat against it, apply a third thin coat and let it dry for 4 hours.
7. Sand the dry patch with the 120-grit sanding sponge in light circles until it is flush with the wall and feels smooth. Wipe the dust off with the dry cloth.
8. Brush a coat of stain-blocking primer over the patch and let it dry for 1 hour, or for the time printed on its label.
9. Paint the patch with one coat of wall paint, extending a few inches beyond the patch. Let it dry for 2 hours. If the patch looks dull or differently shiny than the wall, apply a second coat over the patch and the area around it. If the patch matches the wall, the repair is finished.
10. Wait 24 hours before you wipe or hang anything on the patch.

**Safety:** Wear safety glasses while cutting and sanding so flying gypsum chips don't scratch your eyes or cause eye injury. Wear the N95 mask while sanding so fine joint compound dust doesn't irritate your lungs and cause coughing. Cut away from your body and keep your other hand behind the blade so a slip doesn't cut your fingers. Stand on a stable step stool rather than a chair so you don't fall if the hole is above shoulder height. Open a window and run a fan while priming and painting so paint fumes don't cause headaches or dizziness. If the flashlight shows wires inside the hole, stop before cutting further, because cutting into a live wire can cause a shock or fire.

**Tips:**
- Store leftover wall paint in a sealed jar with a label showing the date, since it stays usable for touch-ups for about 2 years.
- Once lightweight joint compound is opened, close the lid tightly. If it has dried into lumps or formed a hard skin, throw it out and open a fresh tub for the next patch, because hardened compound won't spread smoothly.
- If a new dent appears at knob height within a few months, the door is swinging past the wall, so have a carpenter install a door stop.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | n/a |

## 006 (appliance)

**Question:** My dishwasher finishes its cycle, but there is dirty water sitting in the bottom of the tub. It is not draining. What can I check myself before calling someone?

**Problem:** Dishwasher not draining water at the end of a cycle, so dirty water stays in the bottom of the tub.

**Answer:** The most common causes are a clogged filter at the bottom of the tub, a kinked or clogged drain hose, or a blocked air gap or garbage disposal inlet at the sink. Clean the filter first and test. If the water still stays, check the drain hose and sink connection, then test again. If the tub still holds water after both, the drain pump or its control needs a licensed appliance technician.

**Tools:**
- Rubber gloves
- Bucket
- Towels
- Sponge
- Cup
- Dish brush
- Flashlight
- Screwdriver (flat-blade or Phillips, to match the hose clamp screw)
- Hand drain auger, a coil about 3 feet long with a crank handle
- Phone with a camera for photos

**Steps:**
1. Unplug the dishwasher from the outlet under the sink. If it has no plug and is wired straight into the wall, find its breaker by starting a cycle, then flipping one breaker at a time in the main panel until the dishwasher shuts off. Leave that breaker off. If the plug or outlet is hot, discolored, or smells of burning, stop and call a licensed electrician instead of continuing.
2. Put on rubber gloves. Lay towels around the base of the dishwasher. Use the sponge and cup to bail standing water into the bucket. Pull the bottom dish rack out. The filter is a round plastic cylinder with a handle, sitting in the center of the tub floor. Grip the handle, twist it counterclockwise, and lift the filter out.
3. Pull out any flat mesh screen that sits inside the cylinder. Rinse the cylinder and screen under warm tap water in the sink, scrubbing with the dish brush until no food or grease remains.
4. Shine the flashlight down the round pit the filter sat over, called the sump. Pick out food chunks, bones, or broken glass by hand. Wipe the pit with a damp towel.
5. Put the flat mesh back into the cylinder. Set the cylinder into the sump and turn it clockwise until it stops and locks in place with no wobble. Plug the dishwasher back in, or turn its breaker back on if you turned one off.
6. Run the Drain cycle, or Rinse if there is no Drain setting, and wait until it ends, usually 30 to 60 minutes. Open the door and look at the tub floor. If there is no standing water, the repair is finished. If water is still in the bottom, go on to the next step.
7. Unplug the dishwasher again, or turn its breaker off. Pull the dishwasher forward from under the counter only as far as needed to reach the back. Lift it by its front frame, keeping your back straight.
8. Lay the bucket and towels under the sink-side connection of the drain hose. Take a photo of the hose and its clamp so you remember how they attach.
9. Loosen the metal band clamp on the sink-side end of the drain hose with the screwdriver. Pull the hose off its connection. The connection is where the hose meets the garbage disposal or the air gap on the countertop side. Keep the bucket under it, because water will drain out.
10. Run your fingers along the drain hose. Straighten any kink or flattened spot. If you feel a hard lump inside, feed the drain auger into the hose and turn its crank clockwise to break up the blockage. Pull the auger back out and wipe off any debris.
11. Pour warm tap water from the cup into the open end of the hose and let it run into the bucket for about 1 minute, until the water runs clear.
12. If the hose connects to an air gap, lift the small cap on the countertop next to the faucet off by hand, and pull out debris from the tube underneath with the dish brush. If the hose connects to a garbage disposal, shine the flashlight into the disposal's side inlet. If a plastic or metal disc still blocks the inlet, stop and call a licensed plumber to remove it. If there is no disc, clear any debris you see with the dish brush.
13. Push the hose back onto its connection and tighten the clamp snugly with the screwdriver without crushing the hose. Slide the dishwasher back under the counter so the hose is not pinched. Plug the dishwasher back in, or turn its breaker back on.
14. Run the Drain cycle again and wait until it ends. Open the door and check the tub floor. If there is no standing water, the repair is finished. If water still sits in the bottom, unplug the dishwasher and call a licensed appliance repair technician, because the drain pump or its control needs professional testing or replacement.

**Safety:** Unplug the dishwasher or turn off its breaker before reaching under it so a live wire does not give you a shock. Let the hot water cool for about 15 minutes before opening the tub or pulling out the filter so hot water does not scald your hands. Wear rubber gloves when reaching into the filter well so broken glass or sharp bones do not cut your fingers. Pull the dishwasher out slowly and lift with your legs so you do not strain your back or let it tip and crush your foot. Lay the bucket and towels under the hose before loosening the clamp so spilled drain water does not cause water damage to your cabinets and floor. If the plug, outlet, or wiring is hot, discolored, or smells of burning, stop and call a licensed electrician, since burned wiring can start a fire.

**Tips:**
- Clean the filter every 1 to 3 months, or every few weeks if you often wash greasy pans or cook rice or pasta, since those leave residue that builds up in the filter.
- An early sign of a filter clog is water still sitting in the bottom of the tub after a cycle, or a gurgling sound at the end of a cycle. Clean the filter the same week you notice either one.
- Scrape bones, seeds, and large food scraps off plates before loading, so they do not settle in the sump and jam the drain pump.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 007 (plumbing)

**Question:** My toilet keeps running after every flush, and the tank never seems to stop filling. What's causing it and how do I fix it?

**Problem:** The toilet tank keeps refilling after flushing, and water may run continuously into the overflow tube in the middle of the tank.

**Answer:** Usually it's one of two things. Either the water level in the tank is set above the top of the overflow tube, so water spills into it, or the flapper at the bottom of the tank leaks, so water drains out and the fill valve keeps refilling. Start by checking and lowering the water level. Then check the flapper with food coloring and replace it if it leaks. If the toilet still runs after that, replace the fill valve. If it still refills after all of these, stop and call a licensed plumber.

**Tools:**
- Adjustable pliers
- Flat-head screwdriver
- Towel
- Bucket
- Sponge
- Food coloring, 10 drops of any color
- Phone camera for photos
- Replacement flapper with chain, matched to the size of your flush valve opening, only if the food coloring showed in the bowl
- Replacement fill valve with locknut and tank washer, only if the toilet still runs after the flapper steps

**Steps:**
1. Look at the water line inside the tank. It should sit about 1 inch below the top of the overflow tube, the tall white pipe in the middle of the tank. If the water is higher than that, lower it. The fill valve is the tall plastic column on the left inside the tank, with a cap on top. Turn the small adjustment screw on that cap counterclockwise a quarter turn at a time, or if your valve has a cup float, slide the clip on the column down, until the water sits about 1 inch below the top of the overflow tube. If the water is already at or below that level, make no adjustment. Then flush once and let the tank refill. If the tank stops filling with the water below the top of the overflow tube and no water runs into the tube, the repair is finished. Otherwise go on to the next step.
2. Put 10 drops of food coloring into the tank water. Do not flush. Leave it for 15 minutes without touching the tank, then look in the bowl without flushing. If the bowl water has color, the flapper leaks, so continue with the flapper steps that follow. If the bowl stays clear, the flapper is sealing; go on to the next step.
3. If the bowl turned colored, turn the stop valve clockwise until it stops. The stop valve is the small valve on the water pipe behind the toilet near the floor, and it is the one that feeds the tank. Flush once to empty the tank, then use the sponge to soak up the water left in the bottom. If the tank starts refilling after you have turned the stop valve closed, the stop valve is not closing; stop and call a licensed plumber. Otherwise go on to the next step.
4. If the bowl turned colored, take a photo of how the chain attaches to the flush lever arm inside the tank. Then unhook the chain from the lever arm and unclip the flapper's two ears from the pegs on the overflow tube, and lift the flapper off. Otherwise go on to the next step.
5. If the bowl turned colored, wipe the ring at the bottom of the tank that the flapper sits on with a dry cloth until no grit remains. Otherwise go on to the next step.
6. If the bowl turned colored, clip the new flapper's two ears onto the same pegs on the overflow tube, with the flapper sitting flat over the drain opening. Hook the chain to the same lever arm hole, leaving about half an inch of slack so the chain is not tight when the flapper is down. Otherwise go on to the next step.
7. If the bowl turned colored, turn the stop valve counterclockwise until it stops and let the tank refill. Flush once and let it refill again. If the tank stops filling with the water below the top of the overflow tube and no water runs into the tube, the repair is finished. If the tank still runs, go on to the next step. If the bowl did not turn colored, go on to the next step.
8. If the toilet still runs after the flapper steps, replace the fill valve, starting now. Turn the stop valve clockwise until it stops. The stop valve is the small valve on the water pipe behind the toilet near the floor. Flush once and sponge out the water left in the tank. If the toilet is already fixed, the repair is finished.
9. Place a towel and bucket under the supply hose at the bottom of the tank. Take a photo of where the supply hose connects to the bottom of the fill valve. Unscrew the supply hose nut from the fill valve by hand, or with adjustable pliers turning counterclockwise, and let the water drain into the bucket.
10. Under the tank, unscrew the plastic locknut that holds the fill valve, turning counterclockwise, by hand or with adjustable pliers. Lift the old fill valve out through the top of the tank.
11. Put the new fill valve through the tank hole with the tank washer under the tank. Hand-tighten the locknut, then give it one quarter turn with pliers. Do not overtighten it, because a cracked tank leaks water onto the floor.
12. Set the water level on the new fill valve the same way as the first adjustment: the water should sit about 1 inch below the top of the overflow tube.
13. Reconnect the supply hose to the bottom of the fill valve, hand-tight plus one quarter turn with pliers. Turn the stop valve counterclockwise until it stops. If water drips at the hose connection or the locknut, tighten a quarter turn more. If it still drips, turn the stop valve clockwise until it stops and call a licensed plumber.
14. Flush once and let the tank refill. If the tank stops filling with the water below the top of the overflow tube and no water runs into the tube, the repair is finished. If it still runs, stop and call a licensed plumber.

**Safety:** Turn the stop valve by hand only and do not force it, because an old valve can snap off and spray water across the floor, causing water damage. Lift the tank lid with both hands and set it flat on a towel, because a dropped lid can crack and cut your hands or feet. Wipe up spilled water before you stand on the floor, because a wet floor can make you slip and fall. Hold a towel and bucket under the supply hose when you unscrew it, because water left in the line can soak the floor and cause water damage.

**Tips:**
- Drop-in chlorine or bleach tablets in the tank eat rubber flappers. If you use them, take them out, and a new flapper should last 3 to 5 years instead of 1 or 2.
- An early sign of a slow flapper leak is the tank refilling for a few seconds every 10 to 15 minutes with no one flushing. If you hear that, run the food coloring check before the leak wastes water.
- Hard water mineral buildup can keep the fill valve's rubber seal from closing fully. Once a year, soak that seal with white vinegar on a rag for 30 minutes, then wipe it clean.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 008 (electrical)

**Question:** My ceiling light doesn't come on when I flip the wall switch. What should I check, and can I fix it myself?

**Problem:** Ceiling light stays off when the wall switch is flipped on.

**Answer:** The most common causes are a burned-out bulb, a tripped breaker, or a worn-out wall switch. Check the bulb first, then reset a tripped breaker, then replace the switch. If the light still stays off after the new switch is installed, the fault is in the ceiling wiring or the fixture, so call a licensed electrician.

**Tools:**
- Replacement bulb, same base type and wattage as the old bulb (only if the old bulb is burned out; used in the bulb step)
- Replacement single-pole wall switch rated 15 amps and 120 volts, matching the old switch's type (only if the light stays off after the breaker check; installed in the switch replacement steps)
- Non-contact voltage tester
- Phillips and flathead screwdrivers
- Masking tape and a marker
- Smartphone with a camera
- Step ladder

**Steps:**
1. Flip the wall switch on and wait 10 seconds. If the light comes on, the repair is finished. Otherwise, go on to the next step.
2. Flip the wall switch off and wait 5 minutes if the bulb was on, so it cools. Stand on a step ladder with both feet on the flat top step's floor-side rung, not the top, and unscrew the bulb counterclockwise by hand. Look at the thin wire inside: if it is broken or the glass is blackened, the bulb is burned out. If the bulb is burned out, screw in the replacement bulb, flip the switch on, and if the light comes on the repair is finished. If the replacement bulb doesn't light, unscrew it, screw the old bulb back in, and go on to the next step. If the old bulb looks fine, screw it back in and go on to the next step.
3. Open the breaker panel, a metal box with a door usually found in the garage, basement, or a utility closet. Look at the rows of switches for any breaker stuck in the middle position, between on and off. If one is in the middle, push it fully to off, then fully to on, then flip the wall switch on. If the light comes on, the repair is finished. If the breaker trips again right away, stop and call a licensed electrician, because the circuit has a short. If the breaker holds but the light stays off, go on to the next step. If no breaker is in the middle position, go on to the next step.
4. Flip the main breaker, the largest switch at the top of the panel and labeled main, to off. This cuts power to the whole house, so tell anyone home first.
5. Remove the switch cover plate by unscrewing its two screws and lifting the plate off. Unscrew the two screws holding the switch to the wall box and gently pull the switch out, leaving the wires attached.
6. Look at the wires and the switch body. If any are brown, black, melted, or smell of burning, stop and call a licensed electrician and do not touch them further. Otherwise, go on to the next step.
7. Take a photo of the switch and the wires. Then wrap a strip of masking tape on each wire and write on it where it goes, such as top brass screw, bottom brass screw, or bare ground. Go on to the next step.
8. Touch the non-contact voltage tester to a working outlet to confirm it beeps, then hold it near each wire in the wall box. If it beeps or lights up at any wire, stop and call a licensed electrician, because power is still reaching the box. If it stays silent at every wire, go on to the next step.
9. Loosen the terminal screw on the old switch for each wire and pull the wire free. Loosen the green ground screw and pull the bare ground wire free.
10. Take the replacement switch out of its package. Hook the first taped wire clockwise around its matching screw and tighten it, then do the same for the second wire. Attach the bare ground wire to the green screw. Tighten each screw until no bare copper shows outside it.
11. Push the wires back into the wall box, screw the new switch into the box, and attach the cover plate with its two screws.
12. Turn the main breaker back on. Flip the wall switch on. If the light comes on, the repair is finished. If the light stays off, stop and call a licensed electrician, because the fault is in the ceiling wiring or the fixture.

**Safety:** Turn off the main breaker before touching the switch so you don't get a shock from live wires. Tell anyone in the house before cutting power, so no one is caught in the dark on the stairs and falls. Stand on a step ladder with both feet on its flat top step's floor-side rung, never on the top, so you don't fall and break a bone. Let the bulb cool for 5 minutes before touching it so you don't get burned by its hot glass. Stop and call a licensed electrician if any wire is brown, black, melted, or smells of burning, so the damaged insulation doesn't start a fire.

**Tips:**
- A standard wall switch usually lasts 15 to 20 years; if it feels warm or hums when you flip it, stop and call a licensed electrician, because heat points to a loose connection that can start a fire.
- For a switch you can find in the dark, buy an illuminated switch with a small light that glows when the room light is off.
- Check the fixture's maximum wattage on the label inside the metal socket housing; if bulbs burn out every few months, the bulb may be above that wattage, so switch to a lower-wattage LED.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

Note: "brown, black, melted" reads as burn signs (black = soot); "blackened or sooty" would remove the ambiguity with black hot wires.

## 009 (hvac)

**Question:** My thermostat is set to 72 but the house only gets to 67 and the AC runs nonstop. What should I check before calling someone?

**Problem:** Thermostat is set to 72 degrees, but the house stays around 67 degrees and the system runs continuously without reaching the set temperature.

**Answer:** The most common causes are a dirty air filter, blocked supply vents, debris around the outdoor unit, or weak thermostat batteries. Check them in this order and read the room temperature after each one. If none of them brings the house to the set temperature, the system likely needs refrigerant or coil service, which requires a licensed HVAC technician with professional gauges.

**Tools:**
- New AA batteries, the number your thermostat takes (usually 2 or 3), only if the thermostat screen is blank, dim, or shows a battery icon
- Replacement air filter matching the size printed on the edge of the old filter (for example 16x25x1)
- Work gloves
- Hand rake

**Steps:**
1. Set the thermostat to Cool or Heat, whichever matches the season, with the set temperature about 3 degrees away from the room reading so the system starts running. Wait 20 minutes, then read the room temperature on the screen. If the room has reached the set temperature, the repair is finished. Otherwise, go on to the next step.
2. If the thermostat screen was blank, dim, or showed a battery icon at any point, remove the cover by pulling it straight off the wall base, take out the old batteries, insert new AA batteries with the plus ends matching the marks inside the base, and snap the cover back on. Then set the thermostat as in the previous step, wait 20 minutes, and read the room temperature. If the room has reached the set temperature, the repair is finished. Otherwise, go on to the next step. If the screen was normal, go on to the next step without changing anything.
3. Set the thermostat to Off. Find the air filter in the return air grille, the large wall or ceiling cover with slots, or in the slot at the furnace or air handler. If the grille has a cover, unclip or unscrew it. Slide out the thin filter frame and read the size printed on its edge. Slide in a new filter of the same size with the airflow arrow pointing toward the furnace or blower. Replace the grille cover. Set the thermostat back to Cool or Heat as in the first step, wait 20 minutes, and read the room temperature. If the room has reached the set temperature, the repair is finished. Otherwise, go on to the next step.
4. Walk through the house and fully open every supply register, which is the floor, wall, or ceiling outlet with slats. Move furniture, rugs, or curtains at least 1 foot away from each one. Set the thermostat as in the first step, wait 20 minutes, and read the room temperature. If the room has reached the set temperature, the repair is finished. Otherwise, go on to the next step.
5. Set the thermostat to Off. Find the outdoor condenser, the metal cabinet about 3 feet square with a fan grille on top, outside the house. Find the outdoor disconnect, a gray or metal box mounted on the wall within sight of the unit, and pull its handle or pull-out block to the OFF position. Put on work gloves. Use the hand rake to pull leaves, grass, and debris away from the unit, clearing 2 feet on every side. Do not put any tool or hand into the fan grille. Push the disconnect handle back to ON and set the thermostat to Cool or Heat as in the first step. Wait 20 minutes and read the room temperature. If the room has reached the set temperature, the repair is finished. Otherwise, go on to the next step.
6. Stop and call a licensed HVAC technician. The system likely has a refrigerant leak, a dirty indoor coil, or a failing compressor or blower, and these need professional gauges and repair. Do not add refrigerant yourself.

**Safety:** Set the thermostat to Off before you open the return grille so the blower cannot start and pull your fingers into the fan blades, which can cut or break them. Pull the outdoor disconnect to OFF before touching the outdoor unit, because the wiring inside carries full line voltage that can electrocute you. Wear work gloves when clearing the outdoor unit, because the thin aluminum fins can slice your hands and cause deep cuts. Do not put a tool or your hand into the fan grille, because the fan can start if the system is energized and cut your fingers. If you smell burning or see scorched, melted, or discolored wire insulation, stop and call a licensed electrician, because damaged wiring can start a fire.

**Tips:**
- Replace the filter every 1 to 3 months during heavy use, and check it monthly by holding it up to a light; if you cannot see light through the pleats, replace it.
- Thermostat AA batteries usually last about 1 year, so replace them when the screen dims or the battery icon appears to keep the thermostat from going blank during a cycle.
- Keep the 2-foot clearance around the outdoor unit all year, and clear snow and leaves after storms, since blocked airflow can make the system run without reaching the set temperature.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |

## 010 (general)

**Question:** My interior bedroom door squeaks every time I open or close it. What causes this and how do I stop it?

**Problem:** Interior door squeaks when opened or closed, coming from the hinges.

**Answer:** A door that squeaks at the hinges usually has dry hinge pins or loose hinge screws. Dry pins rub and squeak as the knuckles turn, and loose screws let the door sag and drag against the hinge. Start by spraying the squeaking hinge with white lithium lubricant, which fixes dry pins without taking the door apart. If the squeak stays, tighten the hinge screws. If a screw spins without tightening, its hole is stripped, and you can refill it with glue and toothpicks so the screw grips again. If the squeak still remains after that, the door has sagged out of its frame, and a carpenter needs to rehang or adjust it. This guide covers hinge squeaks only, not latch or strike plate noise.

**Tools:**
- White lithium spray lubricant
- Clean rag
- Screwdriver matching the hinge screw heads (Phillips or flat-head)
- Wood glue (only if a hinge screw spins without tightening)
- 4 wooden toothpicks per stripped hole (only if a hinge screw spins without tightening)

**Steps:**
1. Open and close the door slowly several times and listen to find the squeak. The hinges are the three metal plates along the edge where the door meets the frame, each with rounded knuckles where the plates join. Note which hinge squeaks. The repair below covers the hinges only.
2. Hold the straw of the white lithium spray lubricant about 2 inches from the gap between the knuckles of the squeaking hinge. Spray a one-second burst into the gap at the top of the hinge and another at the bottom.
3. Open and close the door slowly 10 times so the lubricant works down into the pin. Wipe away any drips with a clean rag.
4. Open and close the door again and listen. If the squeak is gone, the repair is finished. Otherwise, go on to the next step.
5. Find the hinge screws: three on the door edge and three on the frame edge of each hinge. Turn each screw of the squeaking hinge clockwise with the screwdriver until it is snug and the head stops turning firmly. Do not twist the screws until the heads strip.
6. Open and close the door again. If the squeak is gone, the repair is finished. Otherwise, go on to the next step.
7. If a screw spun without tightening in step 5, pull that screw out, dip 4 wooden toothpicks in wood glue, push them into the hole, snap them off flush with the surface, and let the glue dry for 1 hour. Then drive the screw back in and snug it. If no screw spun freely, go on to the next step.
8. After the glue has dried, or if no screw spun freely, open and close the door again. If the squeak is gone, the repair is finished. Otherwise, stop and call a carpenter to check whether the door has sagged out of its frame and needs to be rehung or adjusted.

**Safety:** Keep the spray can away from gas burners and pilot lights, because the spray can catch fire and burn your hands and face. Work with a window open, because lubricant spray fumes can irritate your lungs and make you cough. Keep the screwdriver tip fully seated in each screw head, or it can slip and gash your hand. Keep your fingers out of the gap between the door edge and the frame while the door swings, or the door can pinch and crush them.

**Tips:**
- Spray the hinge again every 6 months if it starts squeaking, because the pin wears dry over time.
- Check the hinge screws every 6 months, since daily use loosens them and a loose door squeaks again.
- Wipe any spray that lands on painted trim or the door face right away with a damp rag, because the oily film collects dust.

| D3 tools | D4 scope | D5 context | Check after fix |
|---|---|---|---|
| Y | Y | Y | Y |
