# Exact marking rules for short answers and 6 markers, checked against tools/tests/fake_pupils.js.
# A rule has "k" (groups of tokens; the point is met when every token of one group is found) and
# "x" (patterns that block the point, e.g. the answer the wrong way round or "decrease the current").
# A token written as "/.../" is a regular expression on the lower-case answer; [^.] keeps it inside one sentence.
# Each rule list follows the order of the mark points in the content files.
E = r"(?:(?!endo)[^.])*"   # rest of the sentence, stopping before "endothermic"
N = r"(?:(?!exo)[^.])*"    # rest of the sentence, stopping before "exothermic"
B = r"(?:(?!radio|microwave|infra|visible|ultra|uv|x-?ray|gamma)[^.])*"   # stop at the next EM wave
NEG_HAVE = r"(do not|don't|does not|doesn't|have no|has no|lack)"
MORE = r"(increas\w*|more|bigger|larger|higher|greater|raise|stronger)"
LESS = r"(decrease|less|lower|reduce|smaller|weaker|fewer)"

SAQ_RULES = {
 "4.1-s1": [
  {"k": [["cell wall"], ["wall"], ["cell wal"]], "x": [r"/animal cells? (have|has|contain)[^.]*(wall|chloroplast|vacuole)/", r"/plant cells? " + NEG_HAVE + r"/", r"/both[^.]*(wall|chloroplast)/"]},
  {"x": [r"/animal cells? (have|has|contain)[^.]*(wall|chloroplast|vacuole)/", r"/plant cells? " + NEG_HAVE + r"/", r"/both[^.]*(chloroplast|vacuole)/"]},
 ],
 "4.1-s2": [
  {"k": [[r"/30 ?(\/|divided by|over) ?100/"], ["0.3"], ["300"]]},
  {"k": [["0.3", "mm"], ["0.3", "millimet"], ["300", "μm"], ["300", "um"], ["300", "micromet"]]},
 ],
 "4.1-s3": [
  {},
  {"k": [["partially permeable"], ["partly permeable"], ["semi permeable"], ["semi-permeable"], ["selectively permeable"], [r"/dilute[^.]*(to|into|towards)[^.]*concentrated/"], [r"/weak[^.]*(to|into|towards)[^.]*strong/"]],
   "x": [r"/concentrated[^.]*(to|into|towards)[^.]*dilute/", "active transport", r"/(using|uses|needs|need) energy/", r"/strong[^.]*(to|into)[^.]*weak/", r"/(salt|sugar|glucose|ions|particles|minerals|solute)s? (moves?|goes?|diffuses?|travels?)/"]},
 ],
 "4.1-s4": [
  {"k": [["against"], ["concentration gradient"], [r"/(more|higher) concentrat[^.]*(root|cell|inside)/"], [r"/(root|cell|inside)[^.]*(more|higher|greater) concentrat/"],
         [r"/(low|lower) concentration[^.]*soil/"], [r"/soil[^.]*(low|lower|less) concentrat/"], [r"/soil[^.]*dilute/"], [r"/dilute[^.]*soil/"]],
   "x": [r"/more concentrated in the soil/", r"/soil (is |has |are )?(more|higher) concentrat/", r"/(down|with|along) (the |a )?concentration gradient/", r"/(high|higher) concentration[^.]*soil[^.]*(low|lower)[^.]*root/"]},
  {"k": [["respiration"], ["energy", "mitochondria"]]},
 ],
 "5.5-s1": [
  {"k": [["takes in"], ["take in"], ["taken in"], ["absorb"], [r"/take\w* (heat|energy) in/"], ["temperature fall"], ["temperature decrease"], ["temperature drop"], ["gets colder"], ["gets cold"], ["goes cold"], ["gets cooler"], [r"/temperature (goes|went|gets?) (down|lower)/"], [r"/temperature (drops?|falls?|decreases?)/"]],
   "x": [r"/(not|n't) (take|absorb)/", r"/(give|gives|release|releases) out/", r"/temperature (goes|went|gets?) up/", r"/temperature (rises|increases)/"]},
  {},
 ],
 "5.5-s2": [
  {"x": [r"/-\s?7/"]},
  {"x": [r"/not (an |a )?exo/", r"/(it is|it's|is) (an )?endothermic/"]},
 ],
 "5.5-s3": [
  {"k": [[r"/products?[^.]*(lower|less energy|below)/"], [r"/reactants?[^.]*(higher|more energy|above)/"], [r"/(drop|end|finish|fall)\w*[^.]*lower than (it |where it )?(start|began)/"], [r"/ends? (up )?lower/"]],
   "x": [r"/reactants? (are |is |end up |have |start )?(low|lower|below|less)/", r"/products? (are |is |end up |have |end )?(high|higher|above|more)/"]},
  {"k": [["activation"], ["hump"], ["peak"], ["hill"]], "x": [r"/activation energy is (the )?energy (released|given out)/"]},
 ],
 "5.5-s4": [
  {"x": [r"/without (a )?(lid|insulat|polystyrene)/", r"/no lid/", r"/(not|n't) (use )?(a )?(polystyrene|lid|insulat)/"]},
  {"k": [["repeat"], ["mean"], ["average"], ["stir"], ["precise"], ["digital"], [r"/\d+ times/"], [r"/(do it|repeat) (again|more than once|a few times)/"]], "x": [r"/(not|n't) stir/", r"/(not|n't) repeat/", r"/do it once/"]},
 ],
 "6.6-s1": [
  {"k": [[r"/25 ?(x|\*|times|multiplied by) ?4(?!\d)/"], [r"/4 ?(x|\*|times|multiplied by) ?25/"], ["100"]]},
  {},
 ],
 "6.6-s2": [
  {"k": [[r"/transverse[^.]*(right angle|perpendicular|90)/"], [r"/(right angle|perpendicular|90)[^.]*transverse/"]],
   "x": [r"/longitudinal(?:(?!transverse)[^.,])*(right angle|perpendicular|90)/"]},
  {"k": [[r"/longitudinal[^.]*(parallel|same direction|same way)/"], [r"/(parallel|same direction|same way)[^.]*longitudinal/"]],
   "x": [r"/transverse(?:(?!longitudinal)[^.,])*(parallel|same direction|same way)/"]},
 ],
 "6.6-s3": [
  {"k": [["1/0.25"], ["1 / 0.25"], [r"/1 ?(\/|divided by|over) ?0\.25/"], ["4"]]},
  {"x": [r"/4 ?(s|secs?|seconds?|m|m\/s)\b/"]},
 ],
 "6.6-s4": [
  {"k": [[r"/microwave(?:(?!infra)[^.])*(satellite|cook|oven|phone|mobile|heating food|heat food|heats food|heat up food)/"]]},
  {"k": [[r"/infra ?-?red(?:(?!microwave)[^.])*(heater|camera|remote|grill|toaster|thermal|cook|heat|night)/"]]},
 ],
 "6.6-s5": [
  {"x": [r"/not (very )?ioni/", r"/non-?ioni/"]},
  {},
 ],
 "6.7-s1": [
  {"k": [[r"/permanent[^.]*(own|always|by (it|them)sel)/"], [r"/(own|always)[^.]*permanent/"]],
   "x": [r"/permanent(?:(?!induced)[^.])*(only|becomes|temporar|loses)/"]},
  {"k": [["in a magnetic field"], [r"/in (a |another )?(magnetic )?field/"], [r"/(near|close to|next to) (a |another )?magnet/"], [r"/magnet (is )?(near|nearby|close)/"], ["placed"], ["loses"], ["removed"], ["temporar"], [r"/(take|taken|move|moved|pull|pulled)[^.]*away/"]],
   "x": [r"/induced(?:(?!permanent|not |n't )[^.])*(always|own field|never loses)/"]},
 ],
 "6.7-s3": [
  {"k": [[r"/" + MORE + r"[^.,]*current/"], [r"/current[^.,]*(increase|up|bigger|higher)/"], [r"/(bigger|more|stronger|higher)[^.,]*(battery|batteries|cells|voltage|power supply|p\.?d)/"], [r"/turn\w* up[^.,]*(power|voltage|supply)/"]],
   "x": [r"/" + LESS + r"[^.,]*current/"]},
  {"k": [["iron core"], [r"/(iron|steel|nail)[^.]*core/"], [r"/(more|increase|extra|add)[^.,]*(turns|coils|loops|wraps)/"], ["nail"]],
   "x": [r"/(copper|aluminium|plastic|wood)[^.,]* core/", r"/(fewer|less|decrease|reduce)[^.,]*(turns|coils|loops)/", r"/(take|taking) (out|away) (the )?(iron )?core/", r"/(remove|without|no) (the |an )?(iron )?core/"]},
 ],
 "6.7-s4": [
  {"x": [r"/not (very )?strong/", "weak"]},
  {"k": [["uniform"], ["parallel"], [r"/same (strength|direction)/"], [r"/the same(?! as)/"], [r"/even(ly)? (spaced|field|strength)/"]], "x": [r"/not (the )?same/", r"/not uniform/", r"/not parallel/"]},
 ],
 "6.7-s5": [
  {"k": [[r"/needle[^.]*magnet/"], [r"/compass (is|has)[^.]*magnet/"], ["small magnet"], ["little magnet"]], "x": [r"/not (a |an )?magnet/"]},
  {"k": [[r"/(line|lines|lined) up/"], [r"/points? (to(wards)? )?(the )?north/"], ["align"], [r"/earth'?s?[^.]*field/"]], "x": [r"/core is hot/", "gravity", r"/points? (to(wards)? )?(the )?south/"]},
 ],
}

SIX_RULES = {
 "4.1-x1": [
  {"k": [[r"/(peel|thin|layer|skin|epiderm)/"]], "x": [r"/thick/"]},
  {"k": [["iodine"], ["stain"], ["slide"]]},
  {"k": [["coverslip"], ["cover slip"], ["cover"]], "x": [r"/(cover ?slip|cover)[^.]*flat/", r"/drop the cover/", r"/(don't|dont|do not|no|without) (use )?(a )?cover/"]},
  {"k": [[r"/\b(low|lowest|smallest|least|weakest)\b[^.]*(power|magnification|objective|lens)/"]], "x": [r"/(start|begin)\w* (with|on|at) (the )?(highest|high|biggest)/", r"/(highest|high)[^.]*first/"]},
  {"k": [["coarse"], ["fine"], ["focus"], [r"/(knob|wheel|dial)/"]], "x": [r"/fine[^.]*then[^.]*coarse/"]},
  {"k": [[r"/\b(higher|high|bigger|larger|stronger)\b[^.]*(power|magnification|objective|lens)/"]], "x": [r"/(highest|high)[^.]*first/", r"/(start|begin)\w* (with|on|at) (the )?(highest|high|biggest)/"]},
 ],
 "4.1-x2": [
  {"k": [["cork borer"], [r"/(same|equal)[- ](size|sized|length|mass|shape|dimensions)/"], [r"/(cylinder|chip|piece|core|slice)s? (of )?(the )?(same|equal)/"]], "x": [r"/different (sizes|lengths|shapes)/"]},
  {"k": [[r"/\bweigh\w*\b(?! (them |it |each one )?(after|again|at the end))/"], ["balance"], [r"/(measure|record)[^.]*(length|mass)[^.]*(start|before|first)/"], [r"/(start|before|first)[^.]*(measure|record)[^.]*(length|mass)/"]]},
  {"k": [[r"/(different|range|various|several|each)[^.]*(concentration|strength|solution)/"], [r"/\d(?:[^.]|\.\d)*,(?:[^.]|\.\d)*(sugar|molar| m )/"], [r"/(put|place|leave|soak)[^.]*(sugar|salt)/"]], "x": [r"/same (sugar )?(concentration|solution|strength)/"]},
  {"k": [[r"/(same|equal) (amount of )?time/"], [r"/\d+ ?(hours?|hrs?|minutes?|mins?|days?)/"], [r"/(a|one|next) (day|night)/"], ["overnight"], ["leave"]], "x": [r"/different (times|lengths of time|amounts of time)/"]},
  {"k": [[r"/re-?weigh/"], [r"/weigh[^.]*(again|after|end)/"], [r"/(measure|record)[^.]*again/"], ["blot"], [r"/dry/"]], "x": [r"/(don't|dont|do not|not) dry/"]},
  {"k": [["percent"], ["% change"], ["change in mass"], [r"/(work out|calculate)[^.]*(change|difference)/"]]},
 ],
 "5.5-x1": [
  {"k": [["polystyrene"], [r"/(measure|put|pour|add)[^.]*acid[^.]*(cup|beaker)/"], [r"/\d+ ?cm ?3[^.]*acid/"], ["measuring cylinder"]], "x": [r"/(sodium hydroxide|alkali|naoh) (in|into) (a |the )?(polystyrene )?cup/", r"/add[^.]*acid (each|at a) time/"]},
  {"k": [[r"/(start|initial|first|begin)[^.]*temperature/"], [r"/temperature[^.]*(start|initial|before)/"], [r"/(measure|record|take|read)[^.]*temperature/"], ["thermometer"]], "x": [r"/once at the end/", r"/(heat|warm)[^.]*(bunsen|acid)/"]},
  {"k": [[r"/\d+ ?(cm ?3 )?(of )?(sodium hydroxide|alkali|naoh)/"], ["stir"]], "x": [r"/add[^.]*acid (each|at a) time/", r"/at once/"]},
  {"k": [[r"/(highest|maximum|max|peak|top)/"]], "x": [r"/lowest temperature/"]},
  {"k": [[r"/(repeat|again|keep adding|each time|at a time|more alkali|more sodium)/"]], "x": [r"/same volume/", r"/add[^.]*acid (each|at a) time/", r"/lowest temperature/", r"/add acid/"]},
  {"k": [["graph"], ["plot"], [r"/(work out|calculate|find)[^.]*(change|rise|difference)/"]]},
 ],
 "5.5-x2": [
  {"k": [[r"/exo\w*" + E + r"(give|release|transfer|lose|los)/"]], "x": [r"/exo\w*" + E + r"(take|absorb|colder|cool)/"]},
  {"k": [[r"/exo\w*" + E + r"(rise|increase|goes up|go up|hotter|warmer)/"], [r"/exo\w*" + E + r"(gets?|getting|goes|becomes?|feels?) (hot|warm)/"], [r"/(rise|increase|goes up|go up|hotter|warmer)" + E + r"exo/"]], "x": [r"/exo\w*" + E + r"(take|absorb|colder|cool)/"]},
  {"k": [[r"/exo(?:(?!endo).)*(combustion|burning|neutralis|neutraliz|oxidation|respiration)/"], [r"/(combustion|burning|neutralis|neutraliz|oxidation|respiration)\w*(?:(?!endo)[^.;,])* (is|are) exo/"]]},
  {"k": [[r"/endo\w*" + N + r"(take|absorb|colder|cool|fall|decrease|goes down|go down|drop)/"], [r"/endo\w*" + N + r"(gets?|getting|goes|becomes?|feels?) (cold|cool)/"]], "x": [r"/endo\w*" + N + r"(give|release|hotter|rise|goes up)/"]},
  {"k": [[r"/endo(?:(?!exo).)*(decomposition|citric|hydrogencarbonate|photosynthesis|electrolysis|sherbet)/"], [r"/(decomposition|citric|hydrogencarbonate|photosynthesis|electrolysis|sherbet)\w*(?:(?!exo)[^.;,])* (is|are) endo/"]]},
  {"k": [["hand warmer"], ["cold pack"], ["ice pack"], ["self-heating"], ["self heating"]],
   "x": [r"/(cold|ice) packs? (are|is|use|=) (an? )?exo/", r"/(hand warmers?|self.heating \w+) (are|is|use|=) (an? )?endo/", r"/exothermic (reactions? )?(are |is )?(used )?(in |for |like |eg )(sports )?(cold|ice) pack/", r"/endothermic (reactions? )?(are |is )?(used )?(in |for |like |eg )hand warmer/",
         r"/exo\w*" + E + r"(like|eg|such as|for example) (a |an )?(sports )?(cold|ice) pack/", r"/endo\w*" + N + r"(like|eg|such as|for example) (a |an )?hand warmer/"]},
 ],
 "6.6-x1": [
  {"k": [["ripple tank"], [r"/(vibrat|motor|dipper)/"], [r"/(lamp|shadow)/"]]},
  {"k": [["ruler"], ["metre rule"], [r"/(screen|paper)/"]]},
  {"k": [[r"/(across|over|of) (several|\d+|a few|lots of) waves/"], [r"/(divide|divided)[^.]*wavelength/"], [r"/\d+ waves[^.]*divide/"]], "x": [r"/wavelength by timing/", r"/(across|over) (one|1|a single) wave/", r"/(multiply|times) (it )?by \d+[^.]*wavelength/"]},
  {"k": [[r"/count[^.]*(waves|frequency)/"], [r"/frequency[^.]*(count|divide|stopwatch|timer|second|\d+ ?s\b)/"], [r"/(stopwatch|timer)[^.]*frequency/"]], "x": [r"/frequency by measuring/"]},
  {"k": [[r"/(v|speed) ?= ?(f|frequency)/"], [r"/(frequency|f) ?(x|times|multipl)[^.]*(wavelength|λ)/"], [r"/(times|multiply) (them|these|the 2)/"], [r"/wavelength ?(x|times) ?frequency/"], [r"/speed ?= ?distance ?(\/|divided by|over) ?time/"]], "x": [r"/frequency ?(\/|divided by|over) ?wavelength/", r"/wavelength ?(\/|divided by|over) ?frequency/"]},
  {"k": [["low frequency"], ["photo"], ["camera"], ["video"], ["slow"]]},
 ],
 "6.6-x2": [
  {"k": [[r"/radio waves?" + B + r"(tv|television|broadcast|communicat|radio)/"]]},
  {"k": [[r"/microwaves?" + B + r"(satellite|cook|oven|phone|mobile|heat)/"]]},
  {"k": [[r"/infra ?-?red" + B + r"(heater|camera|remote|grill|toaster|thermal|cook|heat|night)/"]]},
  {"k": [[r"/(visible|light)" + B + r"(fibre|fiber|optic|see|photograph|camera|endoscop)/"]], "x": [r"/(visible|light)" + B + r"heater/"]},
  {"k": [[r"/(ultra-?violet|uv)" + B + r"(lamp|tan|sunbed|skin|cancer|ag|security|fluoresc|steril|burn)/"]]},
  {"k": [[r"/(x-?rays?|gamma)" + B + r"(medic|imag|bone|scan|treat|cancer|ionis|mutat|steril|hospital)/"]], "x": [r"/non-?ionis/", r"/not ionis/", r"/(uv|ultraviolet|radio|visible|light)\w* (is |are )?used for x-?ray/", r"/x-?rays? (are |is )?used for sunbed/"]},
 ],
 "6.7-x1": [
  {"k": [[r"/draw (a line |a box )?(round|around)/"], ["paper"]], "x": [r"/(round|around) the compass/", r"/compass on (a |the )?(sheet of |piece of )?paper/"]},
  {"k": [[r"/compass[^.]*(near|next to|by|at)[^.]*(pole|end|magnet|north|south)/"], [r"/(put|place)[^.]*compass/"]], "x": [r"/(middle|centre|center|on top) of the magnet/", r"/compass on (a |the )?(sheet of |piece of )?paper/"]},
  {"k": [[r"/mark[^.]*(where|dot|needle|point)/"], ["dot"]]},
  {"k": [["tail"], [r"/(back|end) of (it|the compass|the needle) (is )?(on|at) the (dot|mark)/"], [r"/move[^.]*compass/"], [r"/compass[^.]*(to|on) the (dot|mark)/"]], "x": [r"/random/"]},
  {"k": [[r"/(join|connect)/"], ["arrow"]], "x": [r"/arrows?[^.]*(from )?(the )?s(outh)?( pole)? to (the )?n(orth)?\b/"]},
  {"k": [["repeat"], [r"/(different|other|more) (starting )?(points|places|positions|spots|lines)/"], [r"/another (place|point|position|spot|pole)/"], [r"/(do it|start) again/"]]},
 ],
 "6.7-x2": [
  {"k": [[r"/(wrap|wind|coil|wound)/"], ["solenoid"]]},
  {"k": [[r"/(battery|cell|power supply|power pack)/"], [r"/current (flows|through)/"], ["connect"]]},
  {"k": [[r"/current[^.]*(magnetic field|magnet)/"]], "x": ["electric field"]},
  {"k": [[r"/(iron|nail|steel)/"], ["core"]], "x": [r"/(copper|aluminium|plastic|wood)[^.,]* core/", r"/(take|taking) (out|away) (the )?(iron )?core/", r"/(remove|without|no) (the |an )?(iron )?core/"]},
  {"k": [[r"/" + MORE + r"[^.,]*current/"], [r"/current[^.,]*(increase|up)/"], [r"/turn\w* up (the )?current/"]], "x": [r"/" + LESS + r"[^.,]*current/"]},
  {"k": [[r"/(more|increase|extra|add)[^.,]*(turns|coils|loops)/"], [r"/(switch|turn)\w* (it |the current |the magnetism )?off/"], [r"/(iron )?core (makes|make|will make|to make)[^.]*strong/"], [r"/core[^.]*because[^.]*strong/"]],
   "x": [r"/(fewer|less)[^.,]*(turns|coils|loops)/", r"/(copper|aluminium|plastic|wood)[^.,]* core/"]},
 ],
}
