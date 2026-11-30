How it works (crossword_solver.py):

It reads the grid and clues from a .json file or a standard .puz file. The .puz route needs pip install puzpy.
It works out the numbering and the across and down slots from the grid.
It asks Claude through the Anthropic API for several ranked candidate answers per clue, each of the right length.
A backtracking search fills the grid, always taking the most constrained slot first and checking that crossing entries stay fillable. An optional --wordlist file serves as a fallback when a clue's candidates all clash.
It prints the filled grid and can save the answers with --out.

To run it:

pip install anthropic
export ANTHROPIC_API_KEY=...
python crossword_solver.py puzzle.json --per-clue 8 --out answers.json

# ----------------------------------------------------------------

Solve these crossword clues. For each, give up to 8 candidate answers of EXACTLY the stated length, best guess first, letters only, uppercase, no spaces. Reply with only a JSON object mapping the clue id like "12A" to a list of strings.

1A (4 letters): Cannes canful
5A (5 letters): Young pig
10A (3 letters): In the past
13A (5 letters): Circle, ellipse, parabola or hyperbola, in geometry
18A (4 letters): Subject of interest
19A (6 letters): Shirt stiffener
20A (3 letters): "I'm impressed!"
21A (5 letters): Living place
22A (15 letters): The news was so surprising, the poker player declared...
25A (5 letters): Extort money from
26A (9 letters): Protects officially
27A (11 letters): The poet lamented...
29A (5 letters): Bombs at the box office
30A (3 letters): Hi-___
31A (3 letters): Amount of work done by a one dyne force acting over one centimeter
32A (6 letters): Mass producer?
35A (4 letters): Card game for three
38A (7 letters): One of many in a canopy
42A (11 letters): The electrician bristled...
45A (5 letters): Railroad switch
47A (3 letters): Stat for a southpaw
48A (4 letters): Insurance for an outdoor wedding
49A (5 letters): Raptor's base
50A (3 letters): Card game for two
51A (5 letters): Canaries' owner
53A (3 letters): FDR's successor
54A (6 letters): Store with the bull terrier mascot Bullseye
56A (5 letters): Olivier's "Sleuth" co-star
58A (4 letters): Aid partner
59A (4 letters): Defeat soundly
60A (11 letters): NBC and the Harlem Globetrotters celebrated theirs in 2026
62A (17 letters): The comedian joked...
66A (11 letters): Strike callers, at times
68A (4 letters): They're not free of charge
69A (4 letters): Bowen of "Wicked"
70A (5 letters): Morocco's capital
71A (6 letters): "Raw" color in a Crayola crayon box
74A (3 letters): Desperate signal
77A (5 letters): Medieval weapons
79A (3 letters): "___ the season..."
80A (5 letters): Diamond side
81A (4 letters): Sound from a pound
82A (3 letters): Jargon suffix
83A (5 letters): Lab reward
85A (11 letters): The balloonist blustered...
88A (7 letters): California's 381-foot-tall Hyperion, for one
90A (4 letters): Judge
91A (6 letters): Inconvenience
92A (3 letters): One-million link
93A (3 letters): Doctors' org.
95A (5 letters): Change out of pajamas
97A (11 letters): The science fiction writer marveled...
102A (9 letters): Kin of bandages
106A (5 letters): Bring together
107A (15 letters): The minister prayed...
109A (5 letters): Long-winged hawks
110A (3 letters): Opposite of WSW
111A (6 letters): Engenders
112A (4 letters): Poi source
113A (5 letters): Put into action
114A (3 letters): Hog holder
115A (5 letters): Smart
116A (4 letters): Pack
1D (4 letters): Drop back to pass
2D (4 letters): Meteorite metal
3D (4 letters): Zeiss product
4D (8 letters): One problem after another, maybe
5D (5 letters): Performed terribly
6D (5 letters): Can't abide
7D (4 letters): Celestial bodies
8D (3 letters): Powerful club
9D (4 letters): Lessening of hostilities
10D (5 letters): In the know
11D (5 letters): Objectives at the Olympics
12D (4 letters): Night fliers
13D (8 letters): Nightclubs
14D (6 letters): Do a favor for
15D (4 letters): "Joyeux" holiday
16D (4 letters): "Ditto," in citations
17D (4 letters): Hand over
19D (6 letters): Religion with torii gates
23D (5 letters): Criticize savagely
24D (4 letters): Wrongful act
28D (4 letters): Fossil impression
32D (4 letters): Essence
33D (4 letters): GPS suggestions
34D (4 letters): "Freedom ___ free"
35D (4 letters): Engender
36D (4 letters): Wrinkle, as brows
37D (3 letters): Historic time
38D (10 letters): Became
39D (6 letters): Brewing innovation of 1904
40D (5 letters): Bay window
41D (5 letters): Donald Duck's lack
43D (10 letters): Like tonic water
44D (3 letters): Container with a tap
45D (5 letters): Luxurious
46D (5 letters): Half of Hispaniola
52D (5 letters): Diligent effort
54D (4 letters): Loyal
55D (5 letters): Interpreter of omens
56D (3 letters): Colombia's capital?
57D (5 letters): Finish with
59D (5 letters): Evade
60D (3 letters): "Elsbeth" airer
61D (4 letters): 1492 caravel
62D (6 letters): Removed unceremoniously
63D (5 letters): Fibula's neighbor
64D (5 letters): Browned bread
65D (3 letters): Small soldier
66D (5 letters): Keyboard user
67D (5 letters): Bring up
71D (4 letters): Matching
72D (4 letters): SALT concern
73D (3 letters): Slithery swimmer
74D (4 letters): Carpenter's collection
75D (4 letters): Spoken
76D (4 letters): Largest of Scotland's Inner Hebrides
78D (8 letters): Most hard-hearted
80D (3 letters): "For shame!"
81D (8 letters): John Entwistle and Paul McCartney, for two
84D (4 letters): Knock around
86D (6 letters): Engulfs
87D (5 letters): Janet Jackson hit
89D (6 letters): Dean of investments
90D (4 letters): ___ Webster (Twain's jumping frog)
93D (5 letters): Contract negotiator
94D (5 letters): Singer Cyrus
95D (5 letters): Prescription figures
96D (5 letters): Out of practice
97D (4 letters): Make a fake move, in sports
98D (4 letters): Server system
99D (4 letters): Place
100D (4 letters): Elicits an "ooh!" or two
101D (4 letters): Lessens gradually
102D (4 letters): Hard throws, in baseball
103D (4 letters): Duster, e.g.
104D (4 letters): Martinique money
105D (4 letters): Plodding
108D (3 letters): Grassy expanse




{"1A":["FILM","REEL"],"5A":["SHOAT","GILTS","SWINE"],"10A":["AGO"],"13A":["CONIC"],"18A":["LOAN","ITEM","AREA"],"19A":["STARCH"],"20A":["WOW","GEE","OOH"],"21A":["ABODE","HOUSE"],"22A":["THATSAFULLHOUSE"],"25A":["SHAKE","BLEED","STING"],"26A":["SAFEGUARD","CERTIFIES","ENSHRINES"],"27A":[],"29A":["FLOPS","TANKS"],"30A":["DEF","RES","TEC","LOW"],"31A":["ERG"],"32A":["PRIEST"],"35A":["SKAT"],"38A":["TREETOP","BEDPOST"],"42A":[],"45A":["POINT","SPLIT"],"47A":["ERA"],"48A":["RAIN"],"49A":["AERIE"],"50A":["GIN"],"51A":["SPAIN"],"53A":["HST"],"54A":["TARGET"],"56A":["CAINE"],"58A":["ABET","BAND"],"59A":["ROUT","BEAT","LICK"],"60A":["CENTENNIALS"],"62A":[],"66A":["UNIONBOSSES"],"68A":["FEES","TOLL"],"69A":["YANG"],"70A":["RABAT"],"71A":["SIENNA","UMBER"],"74A":["SOS"],"77A":["MACES","LANCE","PIKES"],"79A":["TIS"],"80A":["FACET"],"81A":["WOOF","BARK","ARFS","YIPS"],"82A":["ESE"],"83A":["TREAT"],"85A":[],"88A":["REDWOOD","SEQUOIA"],"90A":["DEEM","RATE"],"91A":["HASSLE","BOTHER"],"92A":["MEG","MIL","SIX"],"93A":["AMA"],"95A":["DRESS"],"97A":[],"102A":["DRESSINGS","ADHESIVES"],"106A":["UNITE","MERGE"],"107A":[],"109A":["KITES"],"110A":["ENE"],"111A":["BREEDS","SPAWNS","BEGETS"],"112A":["TARO"],"113A":["ENACT"],"114A":["STY"],"115A":["SHARP","SAVVY"],"116A":["CRAM","TAMP"],"1D":["FADE"],"2D":["IRON"],"3D":["LENS"],"4D":["MISSTEPS","MISERIES"],"5D":["STUNK"],"6D":["HATES"],"7D":["ORBS"],"8D":["ASH","AXE"],"9D":["THAW"],"10D":["AWARE"],"11D":["GOALS"],"12D":["OWLS","BATS"],"13D":["CABARETS"],"14D":["OBLIGE"],"15D":["NOEL"],"16D":["IDEM","IBID"],"17D":["CEDE"],"19D":["SHINTO"],"23D":["SLATE","ROAST","SLASH","TRASH"],"24D":["TORT"],"28D":["CAST","MOLD"],"32D":["CORE","GIST","PITH","HEART"],"33D":["PATH","TURN","ROAD"],"34D":["ISNT"],"35D":["SIRE"],"36D":["KNIT"],"37D":["ERA"],"38D":["TURNEDINTO"],"39D":["TEABAG"],"40D":["ORIEL"],"41D":["PANTS"],"43D":["CARBONATED"],"44D":["KEG"],"45D":["PLUSH"],"46D":["HAITI"],"52D":["SWEAT","LABOR"],"54D":["TRUE"],"55D":["AUGUR"],"56D":["BOG"],"57D":["ENDED"],"59D":["ELUDE"],"60D":["CBS"],"61D":["NINA"],"62D":["BOOTED","OUSTED"],"63D":["TIBIA"],"64D":["TOAST"],"65D":["ANT"],"66D":["USERS"],"67D":["RAISE","REARS"],"71D":["SAME","EVEN","PAIR"],"72D":["ARMS"],"73D":["EEL"],"74D":["KITS","TOOL"],"75D":["ORAL","SAID"],"76D":["SKYE"],"78D":["CRUELEST","STONIEST"],"80D":["FIE"],"81D":["BASSISTS"],"84D":["KICK","ROAM","BAND"],"86D":["SWAMPS","DROWNS"],"87D":["AGAIN"],"89D":["WITTER"],"90D":["DANL"],"93D":["AGENT"],"94D":["MILEY"],"95D":["DOSES"],"96D":["RUSTY"],"97D":["JUKE","FAKE"],"98D":["HOST"],"99D":["SPOT","SITE"],"100D":["WOWS","AWES"],"101D":["EBBS"],"102D":["HEAT","ZIPS"],"103D":["COAT"],"104D":["EURO"],"105D":["SLOW","DULL"],"108D":["LEA"]}
