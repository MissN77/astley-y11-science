# Pre-teaching (key words), diagnostics (prior knowledge), short answer questions and six mark questions.
# Foundation tier, AQA 8464. Spec points checked against the Core rows of the 8464 PLC.
#
# SAQ mark points: each point is (what the mark scheme says, [keyword groups]).
#   A group is a list of words; the point is suggested when ALL words in ANY one group appear in the answer.
#   The pupil then checks the suggestion against the mark scheme, so the suggestion is never final.
# Six mark questions: indicative content the pupil ticks, then the level descriptors give the band.

KEYWORDS = {
 "4.6": [
  ("Gamete", "A sex cell. Sperm and egg cells in animals. Pollen and egg cells in plants."),
  ("Meiosis", "Cell division that makes gametes. It makes four cells that are all different, each with half the number of chromosomes."),
  ("Mitosis", "Cell division that makes two cells that are exactly the same. Used for growth and repair."),
  ("DNA", "The chemical that carries genetic information. It is two strands twisted into a double helix."),
  ("Gene", "A small section of DNA. Each gene is the code for one protein."),
  ("Genome", "All the genetic material in an organism."),
  ("Allele", "A different version of the same gene. Example: the gene for eye colour has a blue allele and a brown allele."),
  ("Dominant", "An allele that shows its effect even if there is only one copy. Written as a capital letter, such as B."),
  ("Recessive", "An allele that only shows its effect if there are two copies (bb). Written as a small letter."),
  ("Homozygous", "Two alleles that are the same, such as BB or bb."),
  ("Heterozygous", "Two alleles that are different, such as Bb."),
  ("Genotype", "The alleles an organism has, such as Bb."),
  ("Phenotype", "The feature you can see, such as brown eyes."),
  ("Mutation", "A change in DNA. New alleles come from mutations."),
  ("Natural selection", "The individuals best suited to their environment survive, breed and pass on their alleles."),
  ("Selective breeding", "Humans choose parents with a useful feature and breed them, over many generations."),
  ("Genetic engineering", "Putting a gene from one organism into another, to give it a useful feature."),
  ("Extinction", "When there are no members of a species left alive."),
 ],
 "5.6": [
  ("Rate of reaction", "How fast a reaction happens: how quickly reactants are used up or products are made."),
  ("Mean rate", "Amount of product made (or reactant used) divided by the time taken."),
  ("Collision theory", "Particles only react if they hit each other with enough energy."),
  ("Activation energy", "The smallest amount of energy particles need to react."),
  ("Concentration", "How much of a substance is dissolved in a certain volume. More concentrated means more particles."),
  ("Surface area", "The area on the outside of a solid. Smaller pieces give more surface area for particles to hit."),
  ("Catalyst", "A substance that speeds up a reaction but is not used up."),
  ("Enzyme", "A catalyst in living things."),
  ("Reaction profile", "A diagram showing the energy of the reactants and products, and the activation energy."),
  ("Reversible reaction", "A reaction that can go both ways. The products can turn back into the reactants (⇌)."),
  ("Equilibrium", "In a closed container, the forward and backward reactions happen at the same rate."),
  ("Tangent", "A straight line that just touches a curve. Its steepness shows the rate at that moment."),
 ],
 "5.7": [
  ("Crude oil", "A mixture of hydrocarbons made from tiny sea creatures (plankton) buried in mud millions of years ago. It will run out."),
  ("Hydrocarbon", "A compound made of hydrogen and carbon only."),
  ("Alkane", "A hydrocarbon with the formula CₙH₂ₙ₊₂, such as methane CH₄."),
  ("Homologous series", "A family of compounds with the same general formula that react in similar ways."),
  ("Fractional distillation", "Separating crude oil into parts by heating it so it evaporates, then letting each part condense."),
  ("Fraction", "A group of hydrocarbons with a similar number of carbon atoms and similar boiling points."),
  ("Viscosity", "How thick and slow-flowing a liquid is."),
  ("Flammability", "How easily something catches fire."),
  ("Complete combustion", "Burning with plenty of oxygen. Makes carbon dioxide and water."),
  ("Cracking", "Breaking big hydrocarbon molecules into smaller, more useful ones."),
  ("Alkene", "A hydrocarbon that reacts more easily than an alkane. Turns bromine water from orange to colourless."),
  ("Polymer", "A very long molecule made by joining lots of small molecules together."),
 ],
 "5.8": [
  ("Pure substance", "In chemistry: only one element or one compound, with nothing mixed in."),
  ("Mixture", "Two or more substances mixed together but not chemically joined."),
  ("Melting point", "The temperature a solid melts at. A pure substance melts at one exact temperature."),
  ("Formulation", "A mixture made to a recipe to do a job, such as paint or medicine."),
  ("Chromatography", "A way to separate the substances in a mixture, such as the dyes in ink."),
  ("Stationary phase", "The part that stays still: the paper."),
  ("Mobile phase", "The part that moves: the solvent."),
  ("Rf value", "Distance the spot moved ÷ distance the solvent moved. Always between 0 and 1."),
  ("Solvent front", "How far up the paper the solvent has travelled."),
  ("Limewater", "Calcium hydroxide solution. It turns milky (cloudy) with carbon dioxide."),
 ],
 "5.9": [
  ("Atmosphere", "The air around the Earth. About 80% nitrogen and 20% oxygen."),
  ("Photosynthesis", "Plants and algae use carbon dioxide and water to make glucose and oxygen. This made the oxygen in our air."),
  ("Sedimentary rock", "Rock made from layers that settle and harden. Limestone stores carbon."),
  ("Greenhouse gas", "A gas that traps heat in the atmosphere: carbon dioxide, methane and water vapour."),
  ("Greenhouse effect", "Greenhouse gases absorb heat given off by the Earth, which keeps the Earth warm."),
  ("Climate change", "Long-term changes in weather, linked to the Earth's average temperature rising."),
  ("Carbon footprint", "The total greenhouse gases given off by a product, service or event over its whole life."),
  ("Peer review", "Other scientists check the work before it is published."),
  ("Incomplete combustion", "Burning with not enough oxygen. Makes carbon monoxide or soot."),
  ("Particulates", "Tiny bits of solid, such as soot, in the air. They cause global dimming and health problems."),
  ("Acid rain", "Rain made acidic by sulfur dioxide and oxides of nitrogen."),
 ],
 "5.10": [
  ("Finite resource", "A resource that will run out, such as crude oil or metal ores."),
  ("Renewable resource", "A resource that can be replaced, such as wood from trees."),
  ("Sustainable development", "Using resources to meet our needs today without stopping people in the future from meeting theirs."),
  ("Potable water", "Water that is safe to drink."),
  ("Pure water", "Water with nothing else in it at all."),
  ("Sterilise", "Kill the microbes (germs), using chlorine, ozone or ultraviolet light."),
  ("Desalination", "Taking the salt out of sea water, by distillation or reverse osmosis. Uses lots of energy."),
  ("Effluent", "The liquid part of sewage after the solids have settled."),
  ("Sludge", "The solid part of sewage that settles at the bottom."),
  ("Anaerobic digestion", "Microbes break down sewage sludge without oxygen."),
  ("Life cycle assessment", "Looking at a product's effect on the environment at every stage, from raw materials to disposal."),
  ("Recycling", "Using old materials again to make new products."),
 ],
 "6.6": [
  ("Transverse wave", "The wave wobbles at right angles to the way the energy moves, like ripples on water."),
  ("Longitudinal wave", "The wave wobbles in the same direction as the energy moves, like sound in air."),
  ("Compression", "Part of a longitudinal wave where the particles are squashed close together."),
  ("Rarefaction", "Part of a longitudinal wave where the particles are spread out."),
  ("Amplitude", "The height of a wave from the middle (rest) line to the top."),
  ("Wavelength", "The length of one whole wave, for example from one top to the next top."),
  ("Frequency", "How many waves pass a point each second. Measured in hertz (Hz)."),
  ("Period", "The time for one wave to pass. Period = 1 ÷ frequency."),
  ("Wave speed", "How fast the wave carries energy. Wave speed = frequency x wavelength."),
  ("Electromagnetic spectrum", "Radio, microwave, infrared, visible light, ultraviolet, X-rays, gamma. All travel at the same speed in space."),
  ("Refraction", "A wave changing direction when it goes from one material into another."),
  ("Ionising radiation", "Radiation such as X-rays and gamma rays that can damage DNA and cause cancer."),
 ],
 "6.7": [
  ("Magnetic pole", "The ends of a magnet (north and south), where the force is strongest."),
  ("Repel", "Push apart. Two of the same poles repel."),
  ("Attract", "Pull together. A north and a south pole attract."),
  ("Non-contact force", "A force that works without the objects touching, such as magnetism."),
  ("Permanent magnet", "A magnet that always has its own magnetic field."),
  ("Induced magnet", "A material that only becomes a magnet when it is near a magnet. It always attracts."),
  ("Magnetic material", "A material that a magnet attracts: iron, steel, cobalt or nickel."),
  ("Magnetic field", "The space around a magnet where it pushes or pulls on magnets and magnetic materials."),
  ("Plotting compass", "A small compass used to show which way a magnetic field points."),
  ("Solenoid", "A wire wound into a coil. The magnetic field inside is strong and the same all the way through."),
  ("Electromagnet", "A coil of wire (solenoid) with an iron core. It is only a magnet when the current is on."),
 ],
}

# Diagnostic: what pupils need from earlier units and KS3 before starting.
DIAG = {
 "4.6": [
  ("Where is the genetic material found in an animal cell?", "In the nucleus", ["In the cell membrane", "In the cytoplasm only", "In the cell wall"], "Chromosomes are in the nucleus."),
  ("Mitosis produces cells that are:", "genetically identical", ["genetically different", "sex cells", "half the chromosome number"], "Mitosis is used for growth and repair, making identical cells."),
  ("Which cells are made in the testes?", "Sperm cells", ["Egg cells", "Red blood cells", "Nerve cells"], "Testes make sperm; ovaries make eggs."),
  ("Which disease is caused by bacteria and treated with antibiotics?", "Gonorrhoea", ["Measles", "HIV", "A cold"], "Gonorrhoea is caused by bacteria, so antibiotics can treat it. Measles, HIV and colds are caused by viruses."),
  ("A probability of 1 in 4 is the same as:", "25%", ["14%", "40%", "75%"], "1 ÷ 4 = 0.25 = 25%."),
 ],
 "5.6": [
  ("Which is a sign that a chemical reaction is happening?", "Bubbles of gas are given off", ["The substance changes shape", "The liquid is poured", "The solid is cut"], "Gas, colour change and temperature change are signs of a reaction."),
  ("Particles in a gas:", "move quickly in all directions", ["are fixed in place in a pattern", "do not move at all", "only vibrate on the spot"], "Gas particles move quickly and randomly."),
  ("An exothermic reaction:", "transfers energy to the surroundings", ["takes in energy from the surroundings", "has no energy change", "only happens in cold places"], "Exothermic reactions give out energy, so the temperature rises."),
  ("What is the gradient of a line that goes up 10 units over 5 units across?", "2", ["5", "15", "50"], "Gradient = change up ÷ change across = 10 ÷ 5 = 2."),
  ("Which gas makes a squeaky pop with a burning splint?", "Hydrogen", ["Oxygen", "Carbon dioxide", "Nitrogen"], "Metals and acids make hydrogen."),
 ],
 "5.7": [
  ("A compound is:", "two or more elements chemically joined", ["one type of atom only", "a mixture you can filter", "a single element"], "Compounds have elements chemically bonded together."),
  ("What does the formula CO₂ show?", "One carbon atom and two oxygen atoms", ["Two carbon atoms and one oxygen atom", "One cobalt atom", "Two carbon and two oxygen atoms"], "The small number counts the atom before it."),
  ("Boiling point is the temperature at which a liquid:", "turns into a gas", ["turns into a solid", "starts to melt", "dissolves"], "At its boiling point a liquid changes to a gas."),
  ("Which is a fossil fuel?", "Coal", ["Wood", "Hydrogen", "Uranium"], "Coal, oil and natural gas are fossil fuels."),
  ("Combustion is a reaction with:", "oxygen", ["nitrogen", "water", "carbon"], "Combustion is burning in oxygen."),
 ],
 "5.8": [
  ("Which method separates an insoluble solid from a liquid?", "Filtration", ["Distillation", "Chromatography", "Evaporation"], "Filtration traps the insoluble solid."),
  ("Which method gets salt from salt water?", "Evaporation (crystallisation)", ["Filtration (using filter paper)", "Chromatography (on paper)", "Condensation (cooling a gas)"], "Evaporating the water leaves the salt behind."),
  ("A mixture is:", "substances that are not chemically joined", ["only one element on its own", "a compound of bonded elements", "a single pure substance"], "Mixtures can be separated by physical methods."),
  ("What is 3 ÷ 6 as a decimal?", "0.5", ["2", "0.3", "0.6"], "3 ÷ 6 = 0.5."),
  ("Which gas relights a glowing splint?", "Oxygen", ["Hydrogen", "Nitrogen", "Carbon dioxide"], "Oxygen supports burning."),
 ],
 "5.9": [
  ("Which gas do plants take in for photosynthesis?", "Carbon dioxide", ["Oxygen", "Nitrogen", "Methane"], "Plants use carbon dioxide and water to make glucose."),
  ("Which gas makes up most of the air?", "Nitrogen", ["Oxygen", "Carbon dioxide", "Argon"], "About 80% of the air is nitrogen."),
  ("Burning fossil fuels releases:", "carbon dioxide", ["oxygen", "nitrogen only", "hydrogen"], "The carbon in the fuel is oxidised to carbon dioxide."),
  ("What is 1/5 as a percentage?", "20%", ["5%", "15%", "50%"], "1 ÷ 5 = 0.2 = 20%."),
  ("Respiration releases which gas?", "Carbon dioxide", ["Oxygen", "Nitrogen", "Hydrogen"], "Glucose + oxygen → carbon dioxide + water."),
 ],
 "5.10": [
  ("Which process separates a liquid from a solution by boiling and condensing?", "Distillation", ["Filtration", "Chromatography", "Crystallisation"], "Distillation boils the liquid and condenses the vapour."),
  ("Microbes include:", "bacteria", ["minerals", "salts", "metals"], "Bacteria, viruses and fungi are microbes."),
  ("A pH of 7 is:", "neutral", ["strongly acidic", "strongly alkaline", "weakly acidic"], "pH 7 is neutral."),
  ("Which material is made from a metal ore?", "Iron", ["Wood", "Wool", "Paper"], "Iron is extracted from iron ore."),
  ("What does 'recycle' mean?", "Use the material again to make something new", ["Throw it away in a landfill site", "Burn it to release its energy", "Bury it deep in the ground"], "Recycling reprocesses materials."),
 ],
 "6.6": [
  ("Speed is calculated by:", "distance ÷ time", ["time ÷ distance", "distance x time", "distance + time"], "Speed = distance ÷ time."),
  ("Sound cannot travel through:", "a vacuum", ["water", "air", "steel"], "Sound needs particles to travel."),
  ("Which travels faster, light or sound?", "Light", ["Sound", "They travel at the same speed", "Neither travels"], "Light is much faster than sound, so you see lightning before you hear thunder."),
  ("What is 50 x 2?", "100", ["25", "52", "1000"], "50 x 2 = 100."),
  ("What is 1 ÷ 0.5?", "2", ["0.5", "5", "0.2"], "1 ÷ 0.5 = 2."),
 ],
 "6.7": [
  ("Which metal is attracted to a magnet?", "Iron", ["Copper", "Aluminium", "Gold"], "Iron, steel, cobalt and nickel are magnetic."),
  ("What is current?", "The flow of electrical charge", ["The push of a battery", "The resistance of a wire", "The energy of a bulb"], "Current is the rate of flow of charge, measured in amps."),
  ("Which is a non-contact force?", "Gravity", ["Friction", "Air resistance", "Tension"], "Gravity, magnetism and electrostatic forces act at a distance."),
  ("What does a compass needle point to?", "North", ["South", "East", "Upwards"], "A compass lines up with the Earth's magnetic field."),
  ("An insulator:", "does not let current flow easily", ["lets current flow easily", "is always a metal", "is magnetic"], "Plastics are insulators."),
 ],
}

SAQ = {
 "4.6": [
  ("Give two differences between mitosis and meiosis.", 2, [
    ("Mitosis makes identical cells, meiosis makes non-identical (different) cells", [["identical"], ["different"], ["variation"]]),
    ("Mitosis makes 2 cells, meiosis makes 4 cells / meiosis halves the chromosome number", [["four"], ["4"], ["half"], ["halve"], ["23"]]),
  ], "Mitosis makes two genetically identical cells. Meiosis makes four genetically different gametes with half the number of chromosomes."),
  ("Explain why a gamete has half the number of chromosomes of a body cell.", 2, [
    ("So that at fertilisation two gametes join / fuse", [["fertilis"], ["join"], ["fuse"], ["fusion"]]),
    ("And the full (normal) number of chromosomes is restored", [["full"], ["restor"], ["46"], ["normal"]]),
  ], "Gametes join at fertilisation. Halving the number means the fertilised egg has the full number (46) again."),
  ("Define the term 'allele'.", 1, [
    ("A different form of the same gene", [["form", "gene"], ["version", "gene"], ["type", "gene"]]),
  ], "An allele is a different form of the same gene."),
  ("Cystic fibrosis is caused by a recessive allele (f). Two parents are both Ff. Give the probability that their child will have cystic fibrosis.", 1, [
    ("1 in 4 / 25% / 0.25 / 1/4", [["25"], ["1/4"], ["0.25"], ["1 in 4"], ["quarter"]]),
  ], "The cross gives FF, Ff, Ff, ff. Only ff has cystic fibrosis, so the probability is 1 in 4 (25%)."),
  ("Describe how a farmer could use selective breeding to produce cows that make more milk.", 3, [
    ("Choose (select) cows / parents that make the most milk", [["choose"], ["select"], ["pick"]]),
    ("Breed them together", [["breed"], ["mate"]]),
    ("Repeat with the offspring over many generations", [["generation"], ["repeat"], ["again"], ["offspring"]]),
  ], "Choose the cows that make the most milk and a bull from a high-yield line. Breed them. Choose the offspring that make the most milk and breed them. Repeat over many generations."),
  ("Explain how bacteria become resistant to antibiotics.", 3, [
    ("A mutation happens in a bacterium / new strain forms", [["mutat"]]),
    ("Resistant bacteria are not killed by the antibiotic / survive", [["surviv"], ["not killed"], ["not kill"]]),
    ("They reproduce, so the resistant population increases", [["reproduc"], ["multiply"], ["divide"], ["population"]]),
  ], "A mutation gives some bacteria resistance. The antibiotic kills the others but the resistant ones survive. They reproduce, so the resistant strain spreads."),
  ("Give two reasons why the fossil record is incomplete.", 2, [
    ("Early life forms were soft-bodied, so left few traces", [["soft"]]),
    ("Traces were destroyed by geological activity / conditions for fossil formation were rare", [["geolog"], ["destroy"], ["rare"], ["decay"], ["not found"], ["not discovered"]]),
  ], "Many early organisms were soft-bodied, so they left few traces. Geological activity destroyed many of the traces that did form."),
 ],
 "5.6": [
  ("A reaction makes 45 cm³ of gas in 15 seconds. Calculate the mean rate of reaction (mean rate = quantity of product ÷ time). Give the unit.", 2, [
    ("Working: 45 ÷ 15, or the correct answer", [["45", "15"], ["3"]]),
    ("Answer 3 cm³/s", [["3", "cm3/s"], ["3", "cm3 / s"], ["3", "cm cubed per second"], ["3", "cm3 per second"]]),
  ], "Mean rate = 45 ÷ 15 = 3 cm³/s."),
  ("Explain, using collision theory, why increasing the temperature increases the rate of reaction.", 3, [
    ("Particles move faster / have more (kinetic) energy", [["faster"], ["more energy"], ["kinetic"]]),
    ("Collisions are more frequent", [["frequen"], ["more often"], ["more collisions"]]),
    ("More collisions have energy greater than the activation energy / more successful collisions", [["activation"], ["successful"], ["enough energy"]]),
  ], "Particles move faster, so they collide more often. More collisions have at least the activation energy, so more are successful."),
  ("State two ways a catalyst affects a reaction.", 2, [
    ("Increases the rate (speeds it up)", [["rate"], ["speed"], ["faster"], ["quicker"]]),
    ("Is not used up / lowers activation energy / different pathway", [["not used"], ["activation"], ["pathway"], ["unchanged"]]),
  ], "A catalyst increases the rate. It is not used up, and it provides a pathway with a lower activation energy."),
  ("Describe what is meant by equilibrium in a reversible reaction.", 2, [
    ("Forward and reverse reactions happen at the same rate", [["same rate"], ["equal rate"], ["same speed"]]),
    ("In a closed system / no reactants or products escape", [["closed"], ["escape"], ["sealed"]]),
  ], "In a closed system, the forward and reverse reactions take place at exactly the same rate."),
  ("Explain why powdered calcium carbonate reacts faster with acid than lumps of the same mass.", 2, [
    ("Powder has a larger surface area (to volume ratio)", [["surface area"]]),
    ("So collisions are more frequent", [["frequen"], ["more often"], ["more collisions"]]),
  ], "Powder has a larger surface area to volume ratio, so more particles are exposed and collisions happen more frequently."),
 ],
 "5.7": [
  ("Give the general formula of the alkanes and use it to write the formula of an alkane with 5 carbon atoms.", 2, [
    ("CnH2n+2", [["cnh2n+2"], ["c n h 2n+2"], ["2n+2"]]),
    ("C5H12", [["c5h12"]]),
  ], "CₙH₂ₙ₊₂. For n = 5: 2 x 5 + 2 = 12, so C₅H₁₂."),
  ("Describe how crude oil is separated by fractional distillation.", 3, [
    ("Crude oil is heated and evaporates (vaporises)", [["heat"], ["evaporat"], ["vapour"], ["boil"]]),
    ("Vapour rises up the column, which is hotter at the bottom and cooler at the top", [["rise"], ["column"], ["cooler"], ["temperature gradient"]]),
    ("Fractions condense at different heights depending on boiling point", [["condens"]]),
  ], "The crude oil is heated until it evaporates. The vapour rises up a column that is cooler at the top. Each fraction condenses where the temperature falls below its boiling point."),
  ("State the products of the complete combustion of a hydrocarbon.", 2, [
    ("Carbon dioxide", [["carbon dioxide"], ["co2"]]),
    ("Water", [["water"], ["h2o"]]),
  ], "Carbon dioxide and water."),
  ("Describe a test for an alkene and give the result.", 2, [
    ("Add bromine water", [["bromine"]]),
    ("Orange to colourless", [["colourless"], ["decolour"], ["colorless"]]),
  ], "Add bromine water and shake. It turns from orange to colourless if an alkene is present."),
  ("Give two reasons why cracking is carried out.", 2, [
    ("High demand for (petrol) fuels with small molecules / more useful smaller molecules", [["demand"], ["small"], ["fuel"], ["petrol"]]),
    ("Makes alkenes to produce polymers / starting materials for chemicals", [["alkene"], ["polymer"], ["plastic"]]),
  ], "There is high demand for fuels with small molecules, and cracking makes alkenes for polymers and other chemicals."),
 ],
 "5.8": [
  ("Calculate the Rf value of a spot that moved 2.4 cm when the solvent moved 8.0 cm (Rf = distance moved by spot ÷ distance moved by solvent).", 2, [
    ("Working: 2.4 ÷ 8.0, or the correct answer", [["2.4", "8"], ["0.3"]]),
    ("0.3", [["0.3"]]),
  ], "Rf = 2.4 ÷ 8.0 = 0.3."),
  ("Define a formulation and give one example.", 2, [
    ("A mixture designed as a useful product / made in measured quantities", [["mixture"]]),
    ("Paint, medicine, fuel, alloy, fertiliser, cleaning agent, food", [["paint"], ["medicine"], ["fuel"], ["alloy"], ["fertiliser"], ["clean"], ["food"], ["fertilizer"], ["toothpaste"], ["shampoo"]]),
  ], "A formulation is a mixture designed as a useful product, for example paint."),
  ("Describe how to test a gas to show it is carbon dioxide.", 2, [
    ("Bubble through / shake with limewater", [["limewater"], ["lime water"], ["calcium hydroxide"]]),
    ("Turns milky (cloudy)", [["milky"], ["cloudy"]]),
  ], "Bubble the gas through limewater. It turns milky if the gas is carbon dioxide."),
  ("Explain how melting point can show that a substance is pure.", 2, [
    ("A pure substance melts at a specific / sharp / fixed temperature", [["specific"], ["sharp"], ["fixed"], ["exact"], ["single"]]),
    ("Compare with the known value / an impure substance melts over a range", [["range"], ["data"], ["known"], ["compare"]]),
  ], "A pure substance melts at one specific temperature that matches the data book. An impure one melts over a range of temperatures."),
  ("Describe the test for chlorine and the result.", 2, [
    ("Damp litmus paper", [["litmus"]]),
    ("Is bleached / turns white", [["bleach"], ["white"]]),
  ], "Put damp litmus paper into the gas. It is bleached and turns white."),
 ],
 "5.9": [
  ("Give the approximate percentages of nitrogen and oxygen in today's atmosphere.", 2, [
    ("Nitrogen about 80% (78%)", [["80"], ["78"], ["four fifths"], ["4/5"]]),
    ("Oxygen about 20% (21%)", [["20"], ["21"], ["one fifth"], ["1/5"]]),
  ], "Nitrogen about 80% (four-fifths), oxygen about 20% (one-fifth)."),
  ("Explain how oxygen levels in the atmosphere increased.", 2, [
    ("Algae and plants", [["algae"], ["plant"]]),
    ("Photosynthesis produced oxygen", [["photosynth"]]),
  ], "Algae, then plants, produced oxygen by photosynthesis, so the percentage of oxygen gradually increased."),
  ("Give one human activity that increases carbon dioxide and one that increases methane.", 2, [
    ("CO2: burning fossil fuels / deforestation", [["fossil"], ["burning"], ["deforest"], ["cutting down"], ["coal"], ["petrol"], ["car"]]),
    ("Methane: cattle / livestock farming / rice fields / landfill", [["cattle"], ["cow"], ["livestock"], ["rice"], ["landfill"], ["farm"]]),
  ], "Carbon dioxide: burning fossil fuels or deforestation. Methane: cattle farming or rice fields (or landfill)."),
  ("Describe how carbon monoxide is formed and why it is dangerous.", 3, [
    ("Incomplete combustion / not enough oxygen", [["incomplete"], ["not enough oxygen"], ["limited oxygen"], ["lack of oxygen"]]),
    ("It is toxic / poisonous", [["toxic"], ["poison"]]),
    ("Colourless and odourless, so hard to detect", [["colourless"], ["odourless"], ["smell"], ["detect"]]),
  ], "Carbon monoxide forms in incomplete combustion when there is not enough oxygen. It is toxic, and it is colourless and odourless, so it is hard to detect."),
  ("Give two potential effects of global climate change.", 2, [
    ("Effect 1", [["sea level"], ["flood"], ["extreme weather"], ["storm"], ["drought"], ["species"], ["food"], ["ice"], ["melt"], ["habitat"]]),
    ("Effect 2 (a different one)", [["sea level", "storm"], ["sea level", "drought"], ["flood", "drought"], ["species", "food"], ["sea level", "food"], ["sea level", "species"], ["extreme", "species"], ["extreme", "food"], ["ice", "food"], ["ice", "species"], ["sea level", "extreme"], ["flood", "species"], ["flood", "food"], ["drought", "species"]]),
  ], "Rising sea levels, more extreme weather (storms, droughts, floods), changes in species distribution, changes in food production."),
 ],
 "5.10": [
  ("Describe the two main steps used to make fresh water potable in the UK.", 2, [
    ("Filter beds to remove solids", [["filter"]]),
    ("Sterilise with chlorine, ozone or UV to kill microbes", [["sterilis"], ["chlorine"], ["ozone"], ["ultraviolet"], ["uv"], ["steriliz"]]),
  ], "Pass the water through filter beds to remove solids, then sterilise it with chlorine, ozone or UV to kill microbes."),
  ("Explain why potable water is not pure water.", 1, [
    ("It contains dissolved substances (salts)", [["dissolved"], ["salt"], ["mineral"]]),
  ], "Potable water still contains dissolved substances, so it is not pure in the chemical sense."),
  ("Give one method of desalination and one disadvantage.", 2, [
    ("Distillation or reverse osmosis", [["distil"], ["reverse osmosis"], ["osmosis"]]),
    ("Needs a lot of energy / is expensive", [["energy"], ["expensive"], ["cost"]]),
  ], "Distillation or reverse osmosis. Both need large amounts of energy, so they are expensive."),
  ("Name the four main stages assessed in a life cycle assessment.", 2, [
    ("Raw materials and manufacture", [["raw", "manufactur"]]),
    ("Use and disposal", [["use", "dispos"]]),
  ], "Extracting and processing raw materials, manufacturing and packaging, use, and disposal."),
  ("Give two benefits of recycling metals.", 2, [
    ("Saves (finite) resources / less mining", [["resource"], ["mining"], ["ore"], ["finite"], ["quarr"]]),
    ("Uses less energy / less waste or landfill", [["energy"], ["waste"], ["landfill"]]),
  ], "Recycling saves finite ores and reduces mining. It uses less energy and creates less waste."),
 ],
 "6.6": [
  ("A wave has a frequency of 25 Hz and a wavelength of 4 m. Calculate its speed (wave speed = frequency x wavelength). Give the unit.", 2, [
    ("Working: 25 x 4, or the correct answer", [["25", "4"], ["100"]]),
    ("Answer 100 m/s", [["100", "m/s"], ["100", "metres per second"], ["100", "meters per second"]]),
  ], "v = f λ = 25 x 4 = 100 m/s."),
  ("Describe the difference between a transverse wave and a longitudinal wave.", 2, [
    ("Transverse: oscillations at right angles (perpendicular) to energy transfer", [["right angle"], ["perpendicular"], ["90"]]),
    ("Longitudinal: oscillations parallel to energy transfer", [["parallel"], ["same direction"]]),
  ], "In a transverse wave the oscillations are at right angles to the direction of energy transfer. In a longitudinal wave they are parallel."),
  ("A wave has a period of 0.25 s. Calculate its frequency (period = 1 ÷ frequency).", 2, [
    ("Working: 1 ÷ 0.25, or the correct answer", [["1/0.25"], ["1 / 0.25"], ["0.25"], ["4"]]),
    ("4 Hz", [["4"]]),
  ], "f = 1 ÷ 0.25 = 4 Hz."),
  ("Give one use of microwaves and one use of infrared.", 2, [
    ("Microwaves: satellite communications / cooking", [["satellite"], ["cook"], ["microwave oven"]]),
    ("Infrared: heaters / cooking / infrared cameras", [["heater"], ["camera"], ["remote"], ["grill"], ["toaster"], ["thermal"]]),
  ], "Microwaves: satellite communications or cooking food. Infrared: electric heaters, cooking or infrared cameras."),
  ("Explain why X-rays and gamma rays are dangerous.", 2, [
    ("They are ionising", [["ionis"], ["ioniz"]]),
    ("Can cause mutation of genes / cancer", [["mutat"], ["cancer"]]),
  ], "X-rays and gamma rays are ionising radiation, so they can cause gene mutations and cancer."),
 ],
 "6.7": [
  ("Describe the difference between a permanent magnet and an induced magnet.", 2, [
    ("Permanent magnet makes its own magnetic field", [["own"], ["always"]]),
    ("Induced magnet only becomes magnetic in a magnetic field / loses it when removed", [["in a magnetic field"], ["placed"], ["loses"], ["removed"], ["temporar"]]),
  ], "A permanent magnet produces its own field. An induced magnet becomes a magnet only in a magnetic field and loses its magnetism when removed."),
  ("Name two magnetic materials.", 2, [
    ("First correct metal (iron, steel, cobalt, nickel)", [["iron"], ["steel"], ["cobalt"], ["nickel"]]),
    ("A second correct metal", [["iron", "steel"], ["iron", "cobalt"], ["iron", "nickel"], ["steel", "cobalt"], ["steel", "nickel"], ["cobalt", "nickel"]]),
  ], "Any two of iron, steel, cobalt and nickel."),
  ("Give two ways to make an electromagnet stronger.", 2, [
    ("Increase the current", [["current"]]),
    ("Add an iron core / more turns of wire", [["iron core"], ["core"], ["turns"], ["coils"]]),
  ], "Increase the current, or add an iron core (more turns on the coil also works)."),
  ("Describe the magnetic field inside a solenoid.", 2, [
    ("Strong", [["strong"]]),
    ("Uniform (same strength and direction)", [["uniform"], ["same"], ["parallel"], ["even"]]),
  ], "The field inside a solenoid is strong and uniform."),
  ("Explain how a compass gives evidence that the Earth's core is magnetic.", 2, [
    ("The compass needle is a small magnet", [["magnet"]]),
    ("It lines up / points north along the Earth's magnetic field", [["field"], ["north"], ["line"], ["point"]]),
  ], "A compass needle is a small magnet. It always points along the Earth's magnetic field, so the Earth must have a magnetic core."),
 ],
}

# Six mark questions: (question, [indicative content], model answer, spec point)
SIX = {
 "4.6": [
  ("Explain how a species can evolve by natural selection. Use the example of bacteria becoming resistant to antibiotics.", [
    "There is variation in the bacteria population",
    "A mutation produces bacteria that are resistant",
    "The antibiotic kills the bacteria that are not resistant",
    "The resistant bacteria survive",
    "The resistant bacteria reproduce and pass on the resistance gene",
    "Over time the population becomes mostly resistant",
    "Bacteria reproduce quickly, so this happens fast",
  ], "Bacteria in a population show variation. A random mutation can make one bacterium resistant to an antibiotic. When the antibiotic is used, the bacteria that are not resistant are killed. The resistant bacteria survive and reproduce, passing on the gene for resistance. Bacteria reproduce very quickly, so over time most of the population is resistant. This is natural selection.", "4.6.3.4"),
  ("Compare sexual and asexual reproduction.", [
    "Sexual reproduction needs two parents; asexual needs one",
    "Sexual involves gametes fusing; asexual has no fusion of gametes",
    "Sexual: gametes are made by meiosis",
    "Asexual: only mitosis is involved",
    "Sexual offspring show variation; asexual offspring are clones",
    "Sexual mixes genetic information; asexual does not",
  ], "Sexual reproduction needs two parents, and asexual reproduction needs one. In sexual reproduction, gametes made by meiosis fuse at fertilisation, so genetic information from both parents is mixed. This gives variation in the offspring. Asexual reproduction involves only mitosis and no fusion of gametes, so the offspring are genetically identical clones of the parent.", "4.6.1.1"),
 ],
 "5.6": [
  ("Describe a method to investigate how the concentration of hydrochloric acid affects the rate of its reaction with magnesium ribbon.", [
    "Measure a fixed volume of acid with a measuring cylinder",
    "Use the same length / mass of magnesium ribbon",
    "Add the magnesium and start the stopwatch",
    "Collect the gas in a gas syringe (or upturned measuring cylinder)",
    "Measure the volume of gas at regular time intervals",
    "Repeat with different concentrations of acid",
    "Keep the temperature the same",
    "Repeat and calculate a mean",
  ], "Measure 50 cm³ of hydrochloric acid into a conical flask. Connect the flask to a gas syringe. Add a 3 cm strip of magnesium ribbon, seal the flask and start the stopwatch. Record the volume of hydrogen every 10 seconds. Repeat using different concentrations of acid, keeping the volume of acid, the length of magnesium and the temperature the same. Repeat each concentration and calculate a mean rate.", "5.6.1.2"),
  ("Explain, using collision theory, how changing concentration, temperature and surface area affect the rate of a reaction.", [
    "Particles must collide with enough energy (activation energy) to react",
    "Higher concentration: more particles in the same volume",
    "So collisions are more frequent",
    "Higher temperature: particles move faster, so collisions are more frequent",
    "Higher temperature: collisions are more energetic, so more exceed the activation energy",
    "Larger surface area (smaller pieces): more particles exposed, so more frequent collisions",
  ], "Particles react only when they collide with at least the activation energy. A higher concentration puts more particles in the same volume, so collisions are more frequent. A higher temperature makes particles move faster, so they collide more often and more collisions have enough energy. Smaller pieces have a larger surface area, so more particles are exposed and collisions are more frequent. All three increase the rate.", "5.6.1.3"),
 ],
 "5.7": [
  ("Describe how crude oil is separated into fractions and explain why the fractions have different properties.", [
    "Crude oil is heated so it evaporates",
    "The vapour rises up a fractionating column",
    "The column is hot at the bottom and cooler at the top",
    "Fractions condense at different heights depending on their boiling points",
    "Small molecules have low boiling points and leave near the top",
    "Large molecules have high boiling points, are more viscous and less flammable",
  ], "Crude oil is heated until it evaporates. The vapours rise up a fractionating column, which is hot at the bottom and cooler at the top. Each fraction condenses at the height where the temperature falls below its boiling point. Small molecules have low boiling points, so they rise to the top. Large molecules have high boiling points, so they condense near the bottom. Larger molecules are also more viscous and less flammable.", "5.7.1.2"),
  ("Describe what cracking is and explain why it is important.", [
    "Cracking breaks large hydrocarbon molecules into smaller ones",
    "Catalytic cracking: vapour passed over a hot catalyst",
    "Steam cracking: mixed with steam at a very high temperature",
    "Products are alkanes and alkenes",
    "Smaller alkanes are in high demand as fuels (e.g. petrol)",
    "Alkenes are used to make polymers and other chemicals",
  ], "Cracking breaks large hydrocarbons into smaller, more useful molecules. In catalytic cracking the hydrocarbon is heated to a vapour and passed over a hot catalyst. In steam cracking it is mixed with steam at a very high temperature. The products are smaller alkanes and alkenes. There is high demand for fuels with small molecules, such as petrol. The alkenes are used to make polymers and other chemicals.", "5.7.1.4"),
 ],
 "5.8": [
  ("Describe how to use paper chromatography to identify the dyes in an ink.", [
    "Draw a start line in pencil near the bottom of the paper",
    "Put a spot of the ink (and known dyes) on the line",
    "Place the paper in a beaker of solvent with the line above the solvent level",
    "Let the solvent move up the paper, then remove it and mark the solvent front",
    "Measure the distance moved by each spot and by the solvent",
    "Calculate Rf = distance moved by spot ÷ distance moved by solvent",
    "Compare Rf values / spots with known dyes to identify them",
  ], "Draw a pencil line 1 cm from the bottom of the chromatography paper. Put a small spot of the ink and spots of known dyes on the line. Stand the paper in a beaker of solvent so that the line is above the solvent level. Leave until the solvent has nearly reached the top, then mark the solvent front. Measure how far each spot and the solvent moved, and calculate the Rf values. Dyes with the same Rf value as a known dye are that dye.", "5.8.1.3"),
  ("A student has four test tubes, each containing a different gas: hydrogen, oxygen, carbon dioxide and chlorine. Describe how they could identify each gas.", [
    "Hydrogen: burning splint at the mouth of the tube",
    "Hydrogen: burns with a squeaky pop",
    "Oxygen: glowing splint relights",
    "Carbon dioxide: bubble through or shake with limewater",
    "Carbon dioxide: limewater turns milky",
    "Chlorine: damp litmus paper is bleached white",
  ], "Hold a burning splint at the open end of each tube: hydrogen burns with a squeaky pop. Put a glowing splint into the tubes: oxygen relights it. Shake each remaining gas with limewater: carbon dioxide turns it milky. Put damp litmus paper into the last tube: chlorine bleaches it white.", "5.8.2"),
 ],
 "5.9": [
  ("Describe how the Earth's atmosphere has changed from the early atmosphere to today.", [
    "Volcanoes released carbon dioxide, water vapour and nitrogen",
    "Early atmosphere was mainly carbon dioxide with little or no oxygen",
    "Water vapour condensed to form the oceans",
    "Carbon dioxide dissolved in the oceans and formed carbonate sediments",
    "Algae and plants photosynthesised, removing carbon dioxide and adding oxygen",
    "Carbon was locked up in sedimentary rocks and fossil fuels",
    "Nitrogen built up to about 80% of the atmosphere",
  ], "Volcanoes released gases that formed an early atmosphere of mainly carbon dioxide, with little or no oxygen, like Mars and Venus today. Water vapour condensed to form the oceans, and carbon dioxide dissolved in them, forming carbonate sediments. Algae and then plants photosynthesised, which removed carbon dioxide and released oxygen. Carbon was locked up in sedimentary rocks and fossil fuels. Nitrogen from volcanoes gradually built up to about 80%, and oxygen rose to about 20%.", "5.9.1"),
  ("Explain how human activities may be causing global climate change, and describe ways to reduce the effect.", [
    "Greenhouse gases absorb long wavelength radiation from the Earth",
    "Burning fossil fuels / deforestation increase carbon dioxide",
    "Cattle farming / rice fields increase methane",
    "This increases the average global temperature",
    "Effect: sea level rise / extreme weather / changes to species or food",
    "Reduce: renewable energy, saving energy, fewer flights / less meat",
  ], "Greenhouse gases absorb long wavelength radiation given off by the Earth, which keeps the Earth warm. Burning fossil fuels and deforestation add carbon dioxide, and cattle farming and rice fields add methane. More greenhouse gases may increase the average global temperature, causing rising sea levels and more extreme weather. Using renewable energy and saving energy reduce carbon dioxide emissions, and eating less meat reduces methane.", "5.9.2"),
 ],
 "5.10": [
  ("Compare how potable water is made from fresh water in the UK and from sea water in a dry country.", [
    "UK: choose a source of fresh water (lakes, rivers, ground water)",
    "UK: pass through filter beds to remove solids",
    "UK: sterilise with chlorine, ozone or UV to kill microbes",
    "Sea water: desalinate by distillation or reverse osmosis",
    "Desalination needs large amounts of energy, so it is expensive",
    "Fresh water is easier and cheaper to treat",
  ], "In the UK, water is taken from a fresh water source such as a river, lake or ground water. It is passed through filter beds to remove solids, then sterilised with chlorine, ozone or UV light to kill microbes. In a dry country, sea water may have to be desalinated by distillation or reverse osmosis. Desalination needs much more energy, so it is more expensive than treating fresh water.", "5.10.1.2"),
  ("Describe how waste water (sewage) is treated.", [
    "Screening removes large objects",
    "Grit is removed",
    "Sedimentation separates sludge (solid) and effluent (liquid)",
    "Sludge is broken down by anaerobic digestion",
    "Effluent is treated by aerobic biological treatment",
    "Treatment removes organic matter and harmful microbes before release",
  ], "Screening removes large objects, and then grit is removed. In sedimentation tanks, the solids settle to form sludge, leaving liquid effluent on top. The sludge is broken down by anaerobic digestion. The effluent is treated by aerobic biological treatment, using microbes and air. This removes organic matter and harmful microbes so the water is safe to release.", "5.10.1.3"),
 ],
 "6.6": [
  ("Describe a method to measure the speed of water waves in a ripple tank.", [
    "Set up a ripple tank with a vibrating bar and a lamp above to make shadows",
    "Place a ruler next to the shadows / use a screen",
    "Measure the length across several (e.g. 10) waves and divide to find the wavelength",
    "Count the waves passing a point in 10 s and divide by 10 to find the frequency",
    "Calculate speed using v = f λ",
    "Use a low frequency / take a photo to make measuring easier",
  ], "Set up a ripple tank with a vibrating bar and a lamp above it to project the waves onto paper. Place a metre ruler beside the shadows and measure across ten waves, then divide by ten to get the wavelength. Count the number of waves passing a point in 10 seconds and divide by ten to get the frequency. Calculate the wave speed using wave speed = frequency x wavelength.", "6.6.1.2"),
  ("Describe the uses and dangers of different parts of the electromagnetic spectrum.", [
    "Radio waves: television and radio",
    "Microwaves: satellite communications and cooking",
    "Infrared: heaters, cooking, infrared cameras",
    "Visible light: fibre optics",
    "Ultraviolet: energy efficient lamps, sun tanning; can age skin and cause skin cancer",
    "X-rays and gamma: medical imaging and treatment; ionising, cause mutations and cancer",
  ], "Radio waves are used for television and radio, and microwaves for satellite communications and cooking. Infrared is used in heaters and infrared cameras, and visible light in fibre optic communications. Ultraviolet is used in energy efficient lamps and sun tanning, but it can make skin age early and cause skin cancer. X-rays and gamma rays are used in medical imaging and treatment, but they are ionising, so they can cause gene mutations and cancer.", "6.6.2.4"),
 ],
 "6.7": [
  ("Describe how to plot the magnetic field pattern around a bar magnet using a plotting compass.", [
    "Place the magnet on a sheet of paper and draw around it",
    "Put the plotting compass near one pole",
    "Mark a dot where the needle points",
    "Move the compass so its tail is on the dot and mark again",
    "Join the dots to make a field line and add arrows (N to S)",
    "Repeat from different starting points to draw more field lines",
  ], "Put the bar magnet on paper and draw around it. Place a plotting compass next to the north pole and mark a dot at the point of the needle. Move the compass so the tail is on the dot and mark the new point. Keep going until you reach the south pole, then join the dots with a smooth line and add an arrow from north to south. Repeat from different starting points.", "6.7.1.2"),
  ("Describe how to make an electromagnet and explain how to make it stronger.", [
    "Wrap a wire into a coil (solenoid)",
    "Connect to a power supply so a current flows",
    "The current produces a magnetic field",
    "Add an iron core inside the coil",
    "Increase the current to make it stronger",
    "More turns of wire or an iron core make it stronger; the electromagnet can be switched off",
  ], "Wind insulated wire into a coil to make a solenoid and connect it to a power supply. When a current flows, a magnetic field forms, strong and uniform inside the coil. Put an iron nail inside the coil as a core, because this makes the field stronger. Increasing the current also makes the electromagnet stronger. Turning off the current switches the magnetism off.", "6.7.2.1"),
 ],
}

LEVELS = [
 (5, 6, "Level 3 (5 to 6 marks): a detailed, logically ordered answer that covers most of the points."),
 (3, 4, "Level 2 (3 to 4 marks): several relevant points, with some linking."),
 (1, 2, "Level 1 (1 to 2 marks): one or two relevant points."),
]
