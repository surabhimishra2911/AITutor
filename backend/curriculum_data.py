
# Data structure: BOARD -> GRADE -> SUBJECT -> [(Unit, Chapter, Topics[])]

FULL_CURRICULUM = {
    "CBSE": {
        9: {
            "Mathematics": [
                ("Number Systems", "Number Systems", ["Rational Numbers", "Irrational Numbers", "Laws of Exponents"]),
                ("Algebra", "Polynomials", ["Zeros of a Polynomial", "Remainder Theorem", "Factorisation"]),
                ("Coordinate Geometry", "Coordinate Geometry", ["Cartesian System", "Plotting Points"]),
                ("Algebra", "Linear Equations in Two Variables", ["Solution of Linear Equation", "Graph"]),
                ("Geometry", "Introduction to Euclid's Geometry", ["Axioms", "Postulates"]),
                ("Geometry", "Lines and Angles", ["Pairs of Angles", "Parallel Lines", "Angle Sum Property"]),
                ("Geometry", "Triangles", ["Congruence", "ASA/SAS Rules", "Inequalities in Triangle"]),
                ("Geometry", "Quadrilaterals", ["Properties of Parallelogram", "Mid-point Theorem"]),
                ("Geometry", "Circles", ["Chords", "Arcs", "Cyclic Quadrilaterals"]),
                ("Mensuration", "Heron's Formula", ["Area of Triangle", "Applications"]),
                ("Mensuration", "Surface Areas and Volumes", ["Cube", "Cylinder", "Cone", "Sphere"]),
                ("Statistics", "Statistics", ["Data Representation", "Bar Graphs", "Histograms"])
            ],
            "Science": [
                ("Chemistry", "Matter in Our Surroundings", ["States of Matter", "Evaporation"]),
                ("Chemistry", "Is Matter Around Us Pure", ["Mixtures", "Solutions", "Compounds"]),
                ("Chemistry", "Atoms and Molecules", ["Laws of Chemical Combination", "Mole Concept"]),
                ("Chemistry", "Structure of the Atom", ["Bohr's Model", "Valency", "Isotopes"]),
                ("Biology", "The Fundamental Unit of Life", ["Cell Organelles", "Cell Wall"]),
                ("Biology", "Tissues", ["Plant Tissues", "Animal Tissues"]),
                ("Physics", "Motion", ["Velocity", "Acceleration", "Equations of Motion"]),
                ("Physics", "Force and Laws of Motion", ["Inertia", "Newton's Laws", "Momentum"]),
                ("Physics", "Gravitation", ["Universal Law", "Free Fall", "Mass vs Weight"]),
                ("Physics", "Work, Power And Energy", ["Kinetic/Potential Energy", "Power"]),
                ("Physics", "Sound", ["Echo", "Ultrasound", "Sonar"])
            ],
            "Social Science": [
                ("Geography", "India - Size and Location", ["Standard Meridian", "Neighbours"]),
                ("Geography", "Physical Features of India", ["Himalayas", "Plains", "Platea"]),
                ("Geography", "Drainage", ["River Systems", "Lakes"]),
                ("Geography", "Climate", ["Monsoon", "Seasons"]),
                ("Geography", "Natural Vegetation and Wild Life", ["Forest Types", "Conservation"]),
                ("Geography", "Population", ["Size", "Distribution", "Growth"]),
                ("Political Science", "What is Democracy? Why Democracy?", ["Features", "Democracy"]),
                ("Political Science", "Constitutional Design", ["Making", "Guiding Values"]),
                ("Political Science", "Electoral Politics", ["Voter List", "Polling"]),
                ("Political Science", "Working of Institutions", ["Parliament", "Judiciary"]),
                ("Economics", "The Story of Village Palampur", ["Production", "Labor"]),
                ("Economics", "People as Resource", ["Education", "Health", "Employment"]),
                ("Economics", "Poverty as a Challenge", ["Poverty Line", "Anti-poverty measures"]),
                ("History", "The French Revolution", ["Causes", "Republic", "Napoleon"]),
                ("History", "Socialism in Europe and the Russian Revolution", ["Industrialisation"]),
                ("History", "Nazism and the Rise of Hitler", ["Weimar Republic", "The Holocaust"]),
                ("History", "Forest Society and Colonialism", ["Deforestation", "Rebellion"]),
                ("History", "Pastoralists in the Modern World", ["African/Indian Pastoralists"]),
                ("History", "Peasants and Farmers", ["Agricultural History"]),
                ("History", "History and Sport: The Story of Cricket", ["Social History of Cricket"]),
                ("History", "Clothing: A Social History", ["Indian Dress Reform"])
            ],
            "English Language & Literature": [
                # Beehive (Prose)
                ("Beehive (Prose)", "The Fun They Had", ["Isaac Asimov", "Future Schools", "Summary"]),
                ("Beehive (Prose)", "The Sound of Music", ["Evelyn Glennie", "Bismillah Khan", "Perseverance"]),
                ("Beehive (Prose)", "The Little Girl", ["Kezia", "Father-Daughter Relationship", "Fear and Love"]),
                ("Beehive (Prose)", "A Truly Beautiful Mind", ["Albert Einstein", "Genius", "Humanitarianism"]),
                ("Beehive (Prose)", "The Snake and The Mirror", ["Humour", "Irony", "Vaikom Muhammad Basheer"]),
                ("Beehive (Prose)", "My Childhood", ["A.P.J. Abdul Kalam", "Inspiration", "Social Harmony"]),
                ("Beehive (Prose)", "Packing", ["Jerome K. Jerome", "Humour", "Chaos"]),
                ("Beehive (Prose)", "Reach for the Top", ["Santosh Yadav", "Maria Sharapova", "Determination"]),
                ("Beehive (Prose)", "The Bond of Love", ["Kenneth Anderson", "Man-Animal Relationship"]),
                ("Beehive (Prose)", "Kathmandu", ["Vikram Seth", "Travelogue", "Description"]),
                ("Beehive (Prose)", "If I Were You", ["Douglas James", "Play", "Presence of Mind"]),
                # Beehive (Poem)
                ("Beehive (Poem)", "The Road Not Taken", ["Robert Frost", "Choices", "Impact"]),
                ("Beehive (Poem)", "Wind", ["Subramania Bharati", "Strength", "Challenges"]),
                ("Beehive (Poem)", "Rain On The Roof", ["Coates Kinney", "Nature", "Memories"]),
                ("Beehive (Poem)", "The Lake Isle Of Innisfree", ["W.B. Yeats", "Peace", "Solitude"]),
                ("Beehive (Poem)", "A Legend Of The Northland", ["Phoebe Cary", "Greed", "Curse"]),
                ("Beehive (Poem)", "No Men Are Foreign", ["James Kirkup", "Universal Brotherhood"]),
                ("Beehive (Poem)", "The Duck and the Kangaroo", ["Edward Lear", "Nonsense Verse", "Kindness"]),
                ("Beehive (Poem)", "On Killing A Tree", ["Gieve Patel", "Resilience", "Environmental Awareness"]),
                ("Beehive (Poem)", "The Snake Trying", ["W.W.E. Ross", "Harmlessness", "Nature"]),
                ("Beehive (Poem)", "A Slumber Did My Spirit Seal", ["William Wordsworth", "Death", "Grief"]),
                # Moments
                ("Moments", "The Lost Child", ["Mulk Raj Anand", "Fear", "Parental Bond"]),
                ("Moments", "The Adventure Of Toto", ["Ruskin Bond", "Mischief", "Grandfather's Zoo"]),
                ("Moments", "Iswaran The Storyteller", ["R.K. Laxman", "Horror", "Art of Storytelling"]),
                ("Moments", "In The Kingdom Of Fools", ["Kannada Folktale", "Wisdom", "Stupidity"]),
                ("Moments", "The Happy Prince", ["Oscar Wilde", "Sacrifice", "Compassion"]),
                ("Moments", "Weathering The Storm In Ersama", ["Harsh Mander", "Disaster", "Leadership"]),
                ("Moments", "The Last Leaf", ["O. Henry", "Hope", "Sacrifice"]),
                ("Moments", "A House Is Not A Home", ["Zan Gaudioso", "Recovery", "Support"]),
                ("Moments", "The Accidental Tourist", ["Bill Bryson", "Humour", "Clumsiness"]),
                ("Moments", "The Beggar", ["Anton Chekhov", "Transformation", "Kindness"]),
                # Literature Reader
                ("Literature Reader (Fiction)", "How I Taught My Grandmother to Read", ["Sudha Murty", "Determination"]),
                ("Literature Reader (Fiction)", "A Dog Named Duke", ["Loyalty", "Recovery"]),
                ("Literature Reader (Fiction)", "The Man Who Knew Too Much", ["Knowledge", "Boastfulness"]),
                ("Literature Reader (Fiction)", "Keeping It From Harold", ["Family Secrets", "Pride"]),
                ("Literature Reader (Fiction)", "Best Seller", ["Irony", "Marketing"]),
                ("Literature Reader (Poetry)", "The Brook", ["Alfred Lord Tennyson", "Nature", "Eternity"]),
                ("Literature Reader (Poetry)", "The Road Not Taken", ["Choices", "Robert Frost"]),
                ("Literature Reader (Poetry)", "The Solitary Reaper", ["William Wordsworth", "Beauty"]),
                ("Literature Reader (Poetry)", "Lord Ullin’s Daughter", ["Tragedy", "Love"]),
                ("Literature Reader (Poetry)", "The Seven Ages", ["William Shakespeare", "Human Life"]),
                ("Literature Reader (Poetry)", "Oh, I Wish I’d Looked After My Teeth", ["Regret", "Health"]),
                ("Literature Reader (Poetry)", "Song of the Rain", ["Khalil Gibran", "Cycle of Life"]),
                ("Literature Reader (Drama)", "Villa for Sale", ["Sacha Guitry", "Wits", "Business"]),
                ("Literature Reader (Drama)", "The Bishop’s Candlesticks", ["Norman McKinnel", "Redemption"]),
                # Main Course Book
                ("Main Course Book", "People: An Exemplary Leader", ["Leadership", "Qualities"]),
                ("Main Course Book", "Adventure: The Final Flight", ["Courage", "Exploration"]),
                ("Main Course Book", "Environment: The Indian Rhinoceros", ["Conservation", "Wildlife"]),
                ("Main Course Book", "Mystery: Bermuda Triangle", ["Enigma", "Theories"]),
                ("Main Course Book", "Children: Tom Sawyer", ["Mark Twain", "Youthful Energy"]),
                ("Main Course Book", "Sports and Games", ["Humpy Koneru", "Chess", "National Pride"]),
                # Optional Novels
                ("Novels", "Gulliver’s Travels", ["Jonathan Swift", "Satire", "Lilliput"]),
                ("Novels", "Three Men in a Boat", ["Jerome K. Jerome", "Humour", "Thames"]),
                # Workbook & Grammar
                ("Workbook", "Unit 1: Verb Forms", ["Tenses", "Structures"]),
                ("Workbook", "Unit 2: Determiners", ["Articles", "Quantifiers"]),
                ("Workbook", "Unit 3: Future Time Reference", ["Will/Shall", "Going to"]),
                ("Workbook", "Unit 4: Modals", ["Permission", "Possibility", "Obligation"]),
                ("Workbook", "Unit 5: Connectors", ["Conjunctions", "Transitions"]),
                ("Workbook", "Unit 6: The Passive", ["Active to Passive transformation"]),
                ("Workbook", "Unit 7: Reported Speech", ["Direct to Indirect transformation"]),
                ("Workbook", "Unit 8: Prepositions", ["Place", "Time", "Movement"]),
                ("Grammar & Writing", "Grammar: Integrated Practice", ["Gap Filling", "Editing", "Omission"]),
                ("Grammar & Writing", "Writing: Composition", ["Diary Entry", "Article Writing", "Story Writing"]),
                ("Grammar & Writing", "Grammar: Advanced Resource", ["Clauses", "Subject-Verb Concord"])
            ],
            "Hindi Course A": [
                ("Kshitij (Gady)", "दो बैलों की कथा", ["प्रेमचंद", "पशु-प्रेम"]),
                ("Kshitij (Gady)", "ल्हासा की ओर", ["राहुल सांकृत्यायन", "यात्रा-वृत्तांत"]),
                ("Kshitij (Gady)", "उपभोक्तावाद की संस्कृति", ["श्यामाचरण दुबे", "बाज़ारवाद"]),
                ("Kshitij (Gady)", "साँवले सपनों की याद", ["जाबिर हुसैन", "सलीम अली"]),
                ("Kshitij (Gady)", "नाना साहब की पुत्री देवी मैना को भस्म कर दिया गया", ["चपला देवी"]),
                ("Kshitij (Gady)", "प्रेमचंद के फटे जूते", ["हरिशंकर परसाई", "व्यंग्य"]),
                ("Kshitij (Gady)", "मेरे बचपन के दिन", ["महादेवी वर्मा", "संस्मरण"]),
                ("Kshitij (Gady)", "एक कुत्ता और एक मैना", ["हज़ारीप्रसाद द्विवेदी"]),
                ("Kshitij (Kavya)", "साखियाँ एवं सबद", ["कबीर", "सामाजिक सुधार"]),
                ("Kshitij (Kavya)", "वाख", ["ललद्यद", "भक्ति"]),
                ("Kshitij (Kavya)", "सवैये", ["रसखान"]),
                ("Kshitij (Kavya)", "कैदी और कोकिला", ["माखनलाल चतुर्वेदी"]),
                ("Kshitij (Kavya)", "ग्राम श्री", ["सुमित्रानंदन पंत"]),
                ("Kshitij (Kavya)", "चंद्र गहना से लौटती बेर", ["केदारनाथ अग्रवाल"]),
                ("Kshitij (Kavya)", "मेघ आए", ["सर्वेश्वर दयाल सक्सेना"]),
                ("Kshitij (Kavya)", "यमराज की दिशा", ["चंद्रकांत देवताले"]),
                ("Kshitij (Kavya)", "बच्चे काम पर जा रहे हैं", ["राजेश जोशी"]),
                ("Kritika", "इस जल प्रलय में", ["फणीश्वर नाथ रेणु"]),
                ("Kritika", "मेरे संग की औरतें", ["मृदुला गर्ग"]),
                ("Kritika", "रीढ़ की हड्डी", ["जगदीश चंद्र माथुर", "एकांकी"]),
                ("Kritika", "माटी वाली", ["विद्यासागर नौटियाल"]),
                ("Kritika", "किस तरह आखिरकार मैं हिंदी में आया", ["शमशेर बहादुर सिंह"]),
                ("Grammar & Writing", "Grammar: Upsarg & Pratyay", ["Bhasha", "Shabd"]),
                ("Grammar & Writing", "Grammar: Samas", ["Types of Samas"]),
                ("Grammar & Writing", "Grammar: Alankar", ["Shabd-alankar", "Arth-alankar"]),
                ("Grammar & Writing", "Writing Skills", ["Patra Lekhan", "Nibandh", "Samvad"])
            ],
            "Hindi Course B": [
                ("Sparsh (Gady)", "धूल", ["रामविलास शर्मा"]),
                ("Sparsh (Gady)", "दुःख का अधिकार", ["यशपाल"]),
                ("Sparsh (Gady)", "एवरेस्ट : मेरी शिखर यात्रा", ["बचेंद्री पाल"]),
                ("Sparsh (Gady)", "तुम कब जाओगे, अतिथि", ["शरद जोशी"]),
                ("Sparsh (Gady)", "वैज्ञानिक चेतना के वाहक", ["चन्द्र शेखर वेंकट रामन"]),
                ("Sparsh (Gady)", "कीचड़ का काव्य", ["काका कालेलकर"]),
                ("Sparsh (Gady)", "धर्म की आड़", ["गणेशशंकर विद्यार्थी"]),
                ("Sparsh (Gady)", "शक्र तारे के समान", ["स्वामी आनंद"]),
                ("Sparsh (Kavya)", "अब कैसे छूटे राम नाम", ["रैदास"]),
                ("Sparsh (Kavya)", "दोहे", ["रहीम"]),
                ("Sparsh (Kavya)", "आदमी नामा", ["नज़ीर अकबराबादी"]),
                ("Sparsh (Kavya)", "एक फूल की चाह", ["सियारामशरण गुप्त"]),
                ("Sparsh (Kavya)", "गीत-अगीत", ["रामधारी सिंह 'दिनकर'"]),
                ("Sparsh (Kavya)", "अग्नि पथ", ["हरिवंश राय बच्चन"]),
                ("Sparsh (Kavya)", "नए इलाके में - खुशबू रचते हैं हाथ", ["अरुण कमल"]),
                ("Sanchayan", "गिल्लू", ["महादेवी वर्मा"]),
                ("Sanchayan", "स्मृति", ["श्रीराम शर्मा"]),
                ("Sanchayan", "कल्लू कुम्हार की उनाकोटी", ["के. विक्रम सिंह"]),
                ("Sanchayan", "मेरा छोटा-सा निजी पुस्तकालय", ["धर्मवीर भारती"]),
                ("Sanchayan", "हामिद खाँ", ["एस.के. पोटेकाट"]),
                ("Sanchayan", "दिये जल उठे", ["मधुकर उपाध्याय"]),
                ("Grammar & Writing", "Grammar: Sandhi", ["Types of Sandhi"]),
                ("Grammar & Writing", "Grammar: Viram Chinn", ["Punctuation"]),
                ("Grammar & Writing", "Writing Skills", ["Anuched Lekhan", "Vigyapan"])
            ],
            "Sanskrit": [
                ("Shemushi", "भारतीवसन्तगीतिः", ["Poetry", "Nature"]),
                ("Shemushi", "स्वर्णकाकः", ["Moral Values"]),
                ("Shemushi", "गोदोहनम्", ["Duty", "Hard work"]),
                ("Shemushi", "कल्पतरूः", ["Generosity"]),
                ("Shemushi", "सूक्तिमौक्तिकम्", ["Ethics"]),
                ("Shemushi", "भ्रान्तो बालः", ["Concentration"]),
                ("Shemushi", "प्रत्यभिज्ञानम्", ["Drama"]),
                ("Shemushi", "लौहतुला", ["Wit"]),
                ("Shemushi", "सिकतासेतुः", ["Effort"]),
                ("Shemushi", "जटायोः शौर्यम्", ["Valor"]),
                ("Shemushi", "पर्यावरणम्", ["Environment"]),
                ("Shemushi", "वाडमनःप्राणस्वरूपम्", ["Philosophy"]),
                ("Abhyasvan Bhav", "अपठितावबोधनम्", ["Comprehension"]),
                ("Abhyasvan Bhav", "पत्रम्", ["Letter Writing"]),
                ("Abhyasvan Bhav", "चित्रवर्णनम्", ["Picture Description"]),
                ("Abhyasvan Bhav", "संवादानुच्छेदलेखनम्", ["Dialogue"]),
                ("Abhyasvan Bhav", "सन्धिः", ["Sandhi Rules"]),
                ("Abhyasvan Bhav", "समासाः", ["Compound Words"]),
                ("Abhyasvan Bhav", "शब्दरूपाणि", ["Grammar"]),
                ("Abhyasvan Bhav", "धातरूपाणि", ["Verb Forms"])
            ],
            "Artificial Intelligence": [
                ("Self Specific", "Introduction to AI", ["Domains of AI", "AI Ethics", "History"]),
                ("Self Specific", "AI Project Cycle", ["Problem Scoping", "Data Acquisition", "Modelling"]),
                ("Self Specific", "Introduction to Python", ["Python Basics", "Variables", "Lists"]),
                ("Self Specific", "Neural Networks", ["Human Brain vs Neural Network"])
            ],
            "Information Technology": [
                ("Employability Skills", "Communication Skills", ["Methods", "Verbal/Non-verbal"]),
                ("Employability Skills", "Self-Management Skills", ["Confidence", "Strengths"]),
                ("Employability Skills", "ICT Skills", ["Basics", "File Management"]),
                ("Subject Specific", "Digital Documentation", ["Word Processor", "Formatting"]),
                ("Subject Specific", "Electronic Spreadsheet", ["Data", "Formulas"]),
                ("Subject Specific", "Digital Presentation", ["Slides", "Animations"])
            ],
            "Foundation of IT": [
                ("IT Foundations", "Convergence of Technologies", ["Computer/Communication"]),
                ("IT Foundations", "Computer System Organisation", ["Hardware", "CPU"]),
                ("IT Foundations", "Computer Software", ["System/Application"]),
                ("IT Foundations", "Communication Technology", ["Networking", "Protocols"]),
                ("IT Foundations", "Content Technology", ["Digital Content"]),
                ("IT Foundations", "Operating System", ["Windows", "Functions"]),
                ("IT Foundations", "MS-Word 2007 Advanced", ["Mail Merge", "Tables"]),
                ("IT Foundations", "MS-Power Point 2007", ["Visual Aids"]),
                ("IT Foundations", "MS-Excel 2007", ["Functions", "Charts"]),
                ("IT Foundations", "Social Impacts of IT", ["Cyber Ethics", "Safety"])
            ]
        },
        10: {
             "Mathematics": [
                ("Number Systems", "Real Numbers", ["Fundamental Theorem of Arithmetic", "Proofs of Irrationality"]),
                ("Algebra", "Polynomials", ["Zeros and Coefficients", "Division Algorithm"]),
                ("Algebra", "Pair of Linear Equations", ["Substitution", "Elimination", "Cross Multiplication"]),
                ("Algebra", "Quadratic Equations", ["Factorisation", "Quadratic Formula", "Discriminant"]),
                ("Algebra", "Arithmetic Progressions", ["nth Term", "Sum of n Terms"]),
                ("Trigonometry", "Introduction to Trigonometry", ["Ratios", "Identities"]),
                ("Trigonometry", "Applications of Trigonometry", ["Heights and Distances"]),
                ("Statistics & Probability", "Statistics", ["Mean", "Median", "Mode"]),
                ("Statistics & Probability", "Probability", ["Sample Space", "Event Probability"])
            ],
            "Science": [
                  ("Chemistry", "Chemical Reactions and Equations", ["Balancing", "Types of Reactions"]),
                  ("Chemistry", "Acids, Bases and Salts", ["pH Scale", "Common Salts", "Indicators"]),
                  ("Chemistry", "Metals and Non-Metals", ["Reactivity Series", "Ionic Compounds"]),
                  ("Chemistry", "Carbon and its Compounds", ["Functional Groups", "Isomerism", "Soaps"]),
                  ("Biology", "Life Processes", ["Nutrition", "Respiration", "Transportation", "Excretion"]),
                  ("Biology", "Control and Coordination", ["Nervous System", "Brain", "Hormones"]),
                  ("Biology", "How do Organisms Reproduce", ["Asexual", "Sexual", "Reproductive Health"]),
                  ("Biology", "Heredity", ["Mendel's Laws", "Sex Determination"]),
                  ("Physics", "Light - Reflection and Refraction", ["Mirror/Lens Formula", "Refractive Index"]),
                  ("Physics", "The Human Eye and the Colourful World", ["Defects of Vision", "Prism", "Atmospheric Refraction"]),
                  ("Physics", "Electricity", ["Ohm's Law", "Resistance", "Power"]),
                  ("Physics", "Magnetic Effects", ["Magnetism", "EM Induction", "Electric Motor"])
            ],
            "Social Science": [
                ("History", "The Rise of Nationalism in Europe", ["Unification of Germany/Italy"]),
                ("History", "Nationalism in India", ["Non-Cooperation", "Civil Disobedience"]),
                ("Geography", "Resources and Development", ["Resource Planning", "Soil Types"]),
                ("Geography", "Water Resources", ["Dams", "Rainwater Harvesting"]),
                ("Political Science", "Power Sharing", ["Belgium vs Sri Lanka"]),
                ("Political Science", "Federalism", ["Decentralization", "Local Govt"]),
                ("Economics", "Development", ["PCI", "HDI", "Sustainability"]),
            ],
            "English Language & Literature": [
                ("First Flight", "A Letter to God", ["Faith", "Humanity"]),
                ("First Flight", "Nelson Mandela: Long Walk to Freedom", ["Apartheid", "Struggle"]),
                ("First Flight", "Two Stories about Flying", ["Fear", "Courage"]),
                ("First Flight", "From the Diary of Anne Frank", ["Personal Narrative", "Holocaust"]),
                ("First Flight", "Glimpses of India", ["Goa", "Coorg", "Assam"]),
                ("Footprints", "A Triumph of Surgery", ["Pets", "Overindulgence"]),
                ("Footprints", "The Thief's Story", ["Trust", "Transformation"]),
                ("Grammar", "Tenses", ["Usage in Context"]),
                ("Grammar", "Modals", ["Can, Could, May, Might"])
            ],
            "Hindi Course A": [
                ("Kshitij", "Netaji Ka Chashma", ["Patriotism", "Perspective"]),
                ("Kshitij", "Balgobin Bhagat", ["Social Customs", "Music"]),
                ("Kshitij", "Surdas Ke Pad", ["Bhakti", "Language"]),
                ("Kshitij", "Ram-Lakshman-Parshuram Samvad", ["Epics", "Dialogue"])
            ],
            "Artificial Intelligence": [
                ("Subject Specific", "Introduction to AI", ["Review", "Purpose"]),
                ("Subject Specific", "AI Project Cycle", ["Problem Scoping", "Evaluation"]),
                ("Subject Specific", "Natural Language Processing", ["NLP Basics", "Chatbots"]),
                ("Subject Specific", "Computer Vision", ["Image Recognition", "Applications"])
            ],
            "Information Technology": [
                ("Employability", "Communication Skills", ["Methods", "Barriers"]),
                ("Subject Specific", "Digital Documentation", ["Styles", "Templates"]),
                ("Subject Specific", "Electronic Spreadsheet", ["Scenarios", "Macros"]),
                ("Subject Specific", "Database Management System", ["SQL", "Tables"])
            ]
        },
        11: {
            "Mathematics": [
                ("Sets and Functions", "Sets", ["Subsets", "Venn Diagrams"]),
                ("Sets and Functions", "Relations and Functions", ["Cartesian Product", "Domain/Range"]),
                ("Algebra", "Complex Numbers", ["Iota", "Quadratic Equations in C"]),
                ("Algebra", "Permutations and Combinations", ["Factorials", "P&C Formulas"]),
                ("Calculus", "Limits and Derivatives", ["Limits", "Standard Derivatives"])
            ],
             "Physics": [
                ("Kinematics", "Units and Measurements", ["Dimensional Analysis", "Errors"]),
                ("Kinematics", "Motion in a Straight Line", ["Calculus Method for Equations"]),
                ("Kinematics", "Motion in a Plane", ["Projectile Motion", "Vector Addition"]),
                ("Laws of Motion", "Laws of Motion", ["Newton's Laws", "Friction"]),
                ("Work", "Work, Energy and Power", ["Collisions", "Conservative Forces"]),
                ("Rotational Motion", "System of Particles and Rotational Motion", ["Torque", "Angular Momentum"]),
                ("Gravitation", "Gravitation", ["Kepler's Laws", "Escape Velocity"]),
                ("Properties", "Mechanical Properties of Solids", ["Elasticity", "Stress-Strain"]),
                ("Properties", "Mechanical Properties of Fluids", ["Bernoulli's Principle", "Viscosity"]),
                ("Properties", "Thermal Properties of Matter", ["Heat Transfer", "Specific Heat"]),
                ("Properties", "Thermodynamics", ["Laws of Thermo", "Heat Engine"]),
                ("Oscillations", "Oscillations", ["SHM", "Damped Oscillations"]),
                ("Waves", "Waves", ["Wave Motion", "Doppler Effect"])
            ],
             "Chemistry": [
                ("Basic", "Some Basic Concepts", ["Mole Concept", "Empirical Formula"]),
                ("Structure", "Structure of Atom", ["Quantum Numbers", "Electronic Config"]),
                ("Classification", "Classification of Elements", ["Periodicity", "Properties"]),
                ("Bonding", "Chemical Bonding", ["VSEPR Theory", "Hybridization"]),
                ("Equilibrium", "Equilibrium", ["Le Chatelier Principle", "Ionic Equilibrium"]),
                ("Organic", "Organic Chemistry - Basics", ["Nomenclature", "Isomerism"]),
                ("Hydrocarbons", "Hydrocarbons", ["Alkanes", "Alkenes", "Alkynes"])
            ],
            "Biology": [
                ("Living World", "The Living World", ["Taxonomy", "Biological Classification"]),
                ("Cell", "Cell - Unit of Life", ["Eukaryotic Cell", "Cell Cycle"]),
                ("Physiology", "Plant Physiology", ["Photosynthesis", "Respiration"]),
                ("Physiology", "Human Physiology", ["Digestion", "Circulation", "Excretion"])
            ],
            "Accountancy": [
                ("Financial I", "Introduction", ["Double Entry", "GAAP"]),
                ("Financial I", "Recording", ["Journal", "Ledger", "Cash Book"]),
                ("Financial I", "Bank Reconciliation", ["BRS Preparation"]),
                ("Financial I", "Depreciation", ["SLM", "WDV"])
            ],
            "Business Studies": [
                ("Foundation", "Fundamentals", ["Business Risk", "Objectives"]),
                ("Foundation", "Forms of Organisation", ["Sole Trader", "Partnership", "Company"]),
                ("Foundation", "Business Services", ["Banking", "Insurance"])
            ],
            "Economics": [
                ("Statistics", "Collection of Data", ["Sampling", "Questionnaires"]),
                ("Microeconomics", "Consumer Equilibrium", ["Demand", "Utility"]),
                ("Microeconomics", "Producer Behaviour", ["Supply", "Cost", "Revenue"])
            ],
            "History": [
                ("World History", "Writing and City Life", ["Iraq civilization"]),
                ("World History", "An Empire across Three Continents", ["Roman Empire"]),
                ("World History", "Changing Cultural Traditions", ["Renaissance"])
            ],
            "Geography": [
                ("Physical", "Geography as a Discipline", ["Physical vs Human"]),
                ("Physical", "The Earth", ["Origin", "Interior"]),
                ("Physical", "Landforms", ["Geomorphic Processes"])
            ],
            "Political Science": [
                ("Constitution", "Indian Constitution at Work", ["Rights", "Executive", "Legislature"]),
                ("Theory", "Political Theory", ["Liberty", "Equality", "Justice"])
            ],
            "Psychology": [
                ("Introduction", "What is Psychology?", ["Schools of Thought"]),
                ("Methods", "Methods of Enquiry", ["Observation", "Case Study"])
            ],
            "Sociology": [
                ("Basics", "Sociology and Society", ["Concepts", "Social Institutions"]),
                ("Culture", "Culture and Socialization", ["Identity", "Role"])
            ],
            "English Core": [
                ("Hornbill", "The Portrait of a Lady", ["Grandmother's Character", "Changing relationships"]),
                ("Hornbill", "A Photograph", ["Poetry", "Loss"]),
                ("Hornbill", "The Adventure", ["History", "Science fiction"]),
                ("Snapshots", "The Summer of the Beautiful White Horse", ["Trust", "Honesty"]),
                ("Grammar", "Tenses", ["Application in sentences"]),
                ("Grammar", "Re-ordering of Sentences", ["Structure", "Flow"])
            ],
            "Informatics Practices": [
                ("Introduction", "Computer System", ["Evolution", "Memory"]),
                ("Python", "Introduction to Python", ["Syntax", "Variables"]),
                ("Data Handling", "NumPy", ["Arrays", "Operations"])
            ],
            "Physical Education": [
                ("Unit I", "Changing Trends & Career in Physical Education", ["History", "Careers"]),
                ("Unit II", "Olympic Value Education", ["Ancient/Modern Olympics"])
            ]
        },
        12: {
             "Mathematics": [
                ("Relations", "Relations and Functions", ["Inverse Trig"]),
                ("Algebra", "Matrices", ["Operations", "Inverses"]),
                ("Algebra", "Determinants", ["Cramer's Rule", "Properties"]),
                ("Calculus", "Integrals", ["Indefinite", "Definite", "Differential Equations"]),
                ("Probability", "Probability", ["Bayes' Theorem", "Binomial Distribution"])
            ],
             "Physics": [
                ("Electrostatics", "Electric Charges", ["Coulomb's Law"]),
                ("Current", "Current Electricity", ["Kirchhoff's Laws", "Potentiometer"]),
                ("Optics", "Ray Optics", ["Lenses", "Refraction"]),
                ("Electronic", "Semiconductors", ["P-N Junction", "Diodes"])
            ],
             "Chemistry": [
                ("Physical", "Solutions", ["Colligative Properties"]),
                ("Physical", "Chemical Kinetics", ["Rate Laws"]),
                ("Organic", "Haloalkanes", ["SN1/SN2"]),
                ("Organic", "Biomolecules", ["Proteins", "DNA"])
            ],
            "Biology": [
                ("Reproduction", "Human Reproduction", ["Gametogenesis", "Fertilization"]),
                ("Genetics", "Inheritance", ["Mendelism", "DNA Replication"]),
                ("Ecology", "Ecosystem", ["Energy Flow", "Biodiversity"])
            ],
            "Accountancy": [
                ("Partnership", "Fundamentals", ["Partnership Deed", "Appropriation"]),
                ("Partnership", "Admission/Retirement", ["Goodwill", "Revaluation"]),
                ("Company", "Share Capital", ["Issue", "Forfeiture", "Reissue"]),
                ("Analysis", "Financial Statement Analysis", ["Ratios", "Cash Flow"])
            ],
            "Business Studies": [
                ("Management", "Principles", ["Fayol", "Taylor"]),
                ("Management", "Functions", ["Staffing", "Directing", "Controlling"]),
                ("Finance", "Marketing", ["Marketing Mix", "Consumer Protection"])
            ],
            "Economics": [
                ("Macro", "National Income", ["GDP", "Methods of Measurement"]),
                ("Macro", "Money and Banking", ["Central Bank", "Money Supply"]),
                ("Development", "Indian Economy", ["1991 Reforms", "Rural Development"])
            ],
            "History": [
                ("Ancient", "Bricks, Beads and Bones", ["Harappan Civilization"]),
                ("Medieval", "An Imperial Capital", ["Vijayanagara"]),
                ("Modern", "Colonialism and Countryside", ["Official Reports"])
            ],
            "Geography": [
                ("Human", "Human Geography", ["Nature and Scope"]),
                ("Human", "The World Population", ["Density", "Growth"]),
                ("India", "India: People and Economy", ["Resources", "Migration"])
            ],
            "Political Science": [
                ("World", "Contemporary World Politics", ["South Asia", "Security", "Globalization"]),
                ("India", "Politics in India since Independence", ["Nation-building", "Major Developments"])
            ],
            "Sociology": [
                ("Indian Society", "Demographic Structure", ["Rural-Urban Social change"]),
                ("Development", "Social Movements", ["Tribal/Worker/Women Movements"])
            ],
            "English Core": [
                ("Flamingo", "The Last Lesson", ["Language", "Patriotism"]),
                ("Flamingo", "Lost Spring", ["Poverty", "Child Labour"]),
                ("Flamingo", "Deep Water", ["Overcoming Fear"]),
                ("Vistas", "The Third Level", ["Psychology", "Escapism"]),
                ("Advanced", "Journalism and Mass Communication", ["Media Ethics", "Reporting"]),
                ("Writing", "Notice Writing", ["Formal format"]),
                ("Writing", "Article Writing", ["Structure", "Expression"])
            ],
            "Informatics Practices": [
                ("Data Handling", "Data Visualization using Matplotlib", ["Line Chart", "Bar Chart"]),
                ("Database", "Database Query using SQL", ["Joins", "Aggregate Functions"]),
                ("Networking", "Introduction to Computer Networks", ["Types", "Topology"])
            ],
            "Physical Education": [
                ("Unit I", "Management of Sporting Events", ["Committees", "Fixtures"]),
                ("Unit VI", "Test & Measurement in Sports", ["Fitness Tests"])
            ]
        }
    },
    "ICSE": {
        9: {
            "Mathematics": [
                ("Arithmetic", "Rational Numbers", ["Terminating vs Non-Terminating Decimals"]),
                ("Algebra", "Expansions", ["Binomial Expansions"]),
                ("Geometry", "Triangles", ["Congruency Theorems"]),
                ("Commercial", "Compound Interest", ["Interest excluding formula"])
            ],
            "Science": [
                ("Physics", "Measurements", ["Units", "Screw Gauge"]),
                ("Chemistry", "The Language of Chemistry", ["Valency", "Radicals"]),
                ("Biology", "Cell", ["The Basic Unit", "Cell Organelles"])
            ],
            "Social Science": [
                ("History", "Harappan Civilization", ["Seals", "Town Planning"]),
                ("History", "Medieval India", ["The Cholas", "Delhi Sultanate"]),
                ("Geography", "Our World", ["Earth as a Planet", "Structure of the Earth"])
            ],
            "English Language": [
                ("Writing", "Composition", ["Narrative", "Descriptive"]),
                ("Grammar", "Tenses", ["Usage in passages"])
            ],
            "Literature in English": [
                ("Treasure Trove", "The Heart of the Tree", ["Nature", "Future"]),
                ("Treasure Trove", "The Cold Within", ["Prejudice", "Humanity"])
            ],
            "Second Language - Hindi": [
                ("Sahitya Sagar", "Baat Athanni Ki", ["Social Issues"]),
                ("Ekaanki Sanchay", "Sanskaar Aur Bhaavna", ["Family Values"])
            ]
        },
        10: {
            "Mathematics": [
                ("Commercial Mathematics", "Goods and Services Tax (GST)", ["Intra-state vs Inter-state", "Calculation of tax", "Input Tax Credit (ITC)"]),
                ("Commercial Mathematics", "Banking", ["Recurring Deposit Accounts", "Computation of Interest", "Maturity Value"]),
                ("Commercial Mathematics", "Shares and Dividends", ["Face Value vs Market Value", "Dividend Calculation", "Return on Investment"]),
                ("Algebra", "Linear Inequations", ["Solving Linear Inequations", "Number Line Representation", "Real Number Sets"]),
                ("Algebra", "Quadratic Equations", ["Nature of Roots", "Solving by Factorisation", "Quadratic Formula", "Word Problems"]),
                ("Algebra", "Ratio and Proportion", ["Componendo and Dividendo", "Continued Proportion", "Direct/Inverse Variation"]),
                ("Algebra", "Factorisation of Polynomials", ["Remainder Theorem", "Factor Theorem", "Solving Cubic Polynomials"]),
                ("Algebra", "Matrices", ["Order of matrix", "Addition and Subtraction", "Multiplication of Matrices", "Identity Matrix"]),
                ("Algebra", "Arithmetic and Geometric Progression", ["nth Term and Sum of AP", "nth Term and Sum of GP", "Means"]),
                ("Algebra", "Coordinate Geometry", ["Reflection", "Distance and Section Formula", "Equation of a Straight Line", "Slope and Intercept"]),
                ("Geometry", "Similarity", ["Conditions of Similarity", "Basic Proportionality Theorem", "Areas of Similar Triangles"]),
                ("Geometry", "Loci", ["Locus of a point", "Equidistant from Points/Lines", "Locus in Triangles"]),
                ("Geometry", "Circles", ["Chords and Arcs", "Cyclic Quadrilaterals", "Angle Properties"]),
                ("Geometry", "Tangent and Secant Properties", ["Tangent Theorems", "Alternate Segment Theorem", "Intersecting Chords"]),
                ("Mensuration", "Cylinder, Cone and Sphere", ["Surface Area and Volume", "Combination of Solids", "Solid Conversion"]),
                ("Trigonometry", "Trigonometric Identities", ["Proving Identities", "Trigonometric Ratios of Complementary Angles"]),
                ("Trigonometry", "Trigonometry - Heights and Distances", ["Angles of Elevation and Depression", "Solving 2-D Problems", "Use of Math Tables"]),
                ("Statistics", "Measures of Central Tendency", ["Mean (Direct, Shortcut, Step-deviation)", "Median and Mode for Grouped Data", "Quartiles"]),
                ("Statistics", "Graphical Representation", ["Histograms", "Less than Ogive", "Median from Orgive"]),
                ("Probability", "Probability", ["Random Experiments", "Sample Space & Events", "Single Event Problems"])
            ],
            "Science": [
                ("Physics", "Force, Work, Power and Energy", ["Moment of a Force", "Equilibrium", "Center of Gravity", "Work, Power and Energy Units"]),
                ("Physics", "Light", ["Refraction through glass blocks/prisms", "Total Internal Reflection", "Lenses (Converging/Diverging)", "Spectrum"]),
                ("Physics", "Sound", ["Echoes", "Vibrations and Resonance", "Loudness, Pitch and Quality"]),
                ("Physics", "Electricity and Magnetism", ["Ohm's Law", "EMF and Resistance", "Household Circuits", "Magnetic Effects of Current"]),
                ("Physics", "Heat", ["Calorimetry", "Latent Heat", "Specific Heat Capacity"]),
                ("Physics", "Modern Physics", ["Radioactivity", "Nuclear Fission and Fusion"]),
                ("Chemistry", "Periodic Properties and Variations", ["Atomic Size", "Ionization Potential", "Electron Affinity", "Electronegativity"]),
                ("Chemistry", "Chemical Bonding", ["Electrovalent, Covalent and Coordinate Bonding", "Electron Dot Structures"]),
                ("Chemistry", "Study of Acids, Bases and Salts", ["Properties", "Types of Salts", "pH Scale"]),
                ("Chemistry", "Analytical Chemistry", ["Action of NaOH and NH4OH on salt solutions"]),
                ("Chemistry", "Mole Concept and Stoichiometry", ["Gay Lussac's Law", "Avogadro's Law", "Empirical and Molecular Formulas"]),
                ("Chemistry", "Electrolysis", ["Electrolytes", "Applications of Electrolysis", "Electroplating"]),
                ("Chemistry", "Metallurgy", ["Extraction of Metals", "Alloys", "Corrosion"]),
                ("Chemistry", "Study of Compounds", ["Hydrogen Chloride", "Ammonia", "Nitric Acid", "Sulphuric Acid"]),
                ("Chemistry", "Organic Chemistry", ["Homologous Series", "Hydrocarbons (Alkanes, Alkenes, Alkynes)", "Alcohols", "Carboxylic Acids"]),
                ("Biology", "Basic Biology", ["Cell Cycle and Cell Division", "Genetics (Mendel's Laws)", "Structure of Chromosomes"]),
                ("Biology", "Plant Physiology", ["Absorption by Roots", "Transpiration", "Photosynthesis"]),
                ("Biology", "Human Anatomy and Physiology", ["Circulatory System", "Excretory System", "Endocrine System", "Nervous System"]),
                ("Biology", "Population and Pollution", ["Human Evolution", "Pollution Effects", "Population Growth"])
            ],
            "Social Science": [
                ("History", "The First War of Independence", ["Political, Economic, and Social Causes", "Results of the 1857 Revolt"]),
                ("History", "The Indian National Movement", ["Foundation of INC", "The Partition of Bengal", "Non-Cooperation Movement", "Quit India Movement"]),
                ("History", "World War I and II", ["Causes and Consequences of WWI", "Rise of Fascism and Nazism", "The United Nations"]),
                ("Civics", "The Union Parliament", ["Lok Sabha and Rajya Sabha", "Powers and Functions of Parliament"]),
                ("Civics", "The Union Executive", ["The President and Vice-President", "Prime Minister and Council of Ministers"]),
                ("Civics", "The Judiciary", ["The Supreme Court", "The High Courts", "Subordinate Courts"]),
                ("Geography", "Climate of India", ["Factors Affecting Climate", "Seasons of India"]),
                ("Geography", "Soil Resources", ["Types of Soil", "Soil Erosion and Conservation"]),
                ("Geography", "Natural Vegetation", ["Tropical Evergreen, Deciduous, and Desert Forests"]),
                ("Geography", "Water Resources", ["Irrigation Methods", "Rainwater Harvesting"]),
                ("Geography", "Mineral and Energy Resources", ["Iron Ore, Coal, Petroleum", "Non-conventional Sources"]),
                ("Geography", "Agriculture", ["Food Crops (Rice, Wheat)", "Cash Crops (Tea, Coffee)"]),
                ("Geography", "Manufacturing Industries", ["Agro-based vs Mineral-based Industries"]),
                ("Geography", "Transport and Waste Management", ["Roadways, Railways, Waterways", "Waste Disposal"])
            ],
            "Computer Applications": [
                ("OOP Concepts", "Object Oriented Programming Concepts", ["Encapsulation", "Inheritance", "Polymorphism", "Abstraction"]),
                ("Java Basics", "Elementary Concepts of Objects and Classes", ["Data Types", "Variables", "Operators in Java"]),
                ("Java Programming", "Mathematical Library Methods", ["Math.pow, Math.sqrt, Math.abs", "Round, Ceil, Floor"]),
                ("Control Flow", "Conditional and Iterative Constructs", ["If-Else", "Switch-Case", "For, While, Do-While Loops"]),
                ("Classes and Methods", "Constructors and User-defined Methods", ["Constructor Overloading", "Method Overloading", "Access Specifiers"]),
                ("Data Handling", "Arrays and String Handling", ["Single and Double Dimensional Arrays", "String Class Methods", "Wrapper Classes"])
            ],
            "English Language": [
                ("Writing", "Formal and Informal Letters", ["Business Letters", "Letters to Editor", "Applications"]),
                ("Writing", "Notice and Email Writing", ["Drafting Notices", "Professional Emails"]),
                ("Grammar", "Transformation of Sentences", ["Active to Passive", "Direct to Indirect", "Prepositions", "Tenses"])
            ],
            "Literature in English": [
                ("Drama", "The Merchant of Venice", ["Act III", "Act IV", "Act V", "William Shakespeare"]),
                ("Treasure Trove (Stories)", "Short Stories", ["With the Photographer", "The Elevator", "The Girl Who Can", "The Pedestrian", "The Last Lesson"]),
                ("Treasure Trove (Poems)", "Poetry", ["Haunted Houses", "The Glove and the Lions", "When Great Trees Fall", "A Considerable Speck", "The Power of Music"])
            ],
            "Second Language - Hindi": [
                ("Sahitya Sagar", "Stories and Poems", ["Bhed Aur Bhediye", "Baat Athanni Ki", "Kaaki", "Vinay Ke Pad"]),
                ("Naya Raasta", "Novel Study", ["Storyline", "Character Sketches", "Themes of Empowerment"])
            ]
        },
        11: {
            "Mathematics": [
                ("Sets and Functions", "Sets", ["Venn Diagrams", "Product of Sets"]),
                ("Sets and Functions", "Relations & Functions", ["Domain & Range", "Types of Functions"]),
                ("Algebra", "Complex Numbers", ["Iota", "Square Root", "De Moivre Theory introduction"]),
                ("Algebra", "Quadratic Equations", ["Nature of Roots", "Complex Roots"]),
                ("Coordinate Geometry", "Circles", ["General Equation", "Tangents"])
            ],
            "Physics": [
                ("Units and Measurements", "Dimensions", ["Applications of Dimensional Analysis", "Errors"]),
                ("Mechanics", "Motion in a Plane", ["Projectiles", "Uniform Circular Motion"]),
                ("Mechanics", "Newton's Laws of Motion", ["Friction", "Centripetal Force"]),
                ("Dynamics", "Rotational Motion", ["Moment of Inertia", "Torque", "Angular Momentum"])
            ],
            "Chemistry": [
                ("Basic Concepts", "Atomic Structure", ["Quantum Numbers", "Pauli's Principle"]),
                ("Bonding", "Chemical Bonding", ["VSEPR Theory", "Hybridization", "Dipole Moment"]),
                ("Physical", "Thermodynamics", ["First Law", "Enthalpy", "Entropy"])
            ],
            "Biology": [
                ("Diversity", "Biological Classification", ["Five Kingdom System"]),
                ("Structure", "Morphology of Flowering Plants", ["Roots", "Stems", "Leaves"]),
                ("Organization", "Structural Organization in Animals", ["Tissues", "Cockroach Analysis"])
            ],
            "Accounts": [
                ("Basics", "Double Entry System", ["Accounting Equation"]),
                ("Basics", "Journal, Ledger and Trial Balance", ["Rules of Debit and Credit"]),
                ("Recording", "Final Accounts", ["Trading and P&L Account", "Balance Sheet"]),
                ("Non-Profit", "Accounts of Non-Profit Organizations", ["Receipts and Payments"])
            ],
            "Commerce": [
                ("Business", "Nature and Purpose of Business", ["Classification of Business Activities"]),
                ("Ownership", "Forms of Business Organizations", ["Sole Proprietorship", "Partnership", "Company"]),
                ("Finance", "Sources of Business Finance", ["Shares", "Debentures", "Loans"])
            ],
            "Economics": [
                ("Microeconomics", "Consumer Behaviour", ["Utility Analysis", "Indifference Curves"]),
                ("Microeconomics", "Demand and Supply", ["Elasticity", "Market Equilibrium"]),
                ("Indian Economy", "Planning in India", ["NITI Aayog", "Five Year Plans"])
            ],
            "Computer Science": [
                ("Basics", "Data Representation", ["Binary", "Octal", "Hexadecimal"]),
                ("Programming", "Introduction to Java", ["Classes", "Objects", "Data Types"]),
                ("Programming", "Control Structures", ["If-Else", "Switch-Case", "Loops"])
            ],
            "English Language": [
                ("Writing", "Directed Writing", ["Articles", "Book Reviews", "Speech Writing"]),
                ("Grammar", "Prepositions", ["Idiomatic Use"]),
                ("Grammar", "Transformation of Sentences", ["Active/Passive", "Direct/Indirect"])
            ],
            "Literature in English": [
                ("Drama", "The Tempest", ["Act I & II", "Prospero", "Miranda", "Caliban"]),
                ("Poetry", "Reverie", ["The Darkling Thrush", "Birches", "Dover Beach"]),
                ("Prose", "Echoes", ["Salvatore", "Fritz", "Quality"])
            ],
            "History": [
                ("World History", "World War I", ["Causes", "Treaty of Versailles"]),
                ("World History", "Rise of Peace Movements", ["League of Nations"]),
                ("Indian History", "The Growth of Nationalism", ["INC Foundation", "The Swadeshi Movement"])
            ],
            "Political Science": [
                ("Theory", "Fundamental Concepts", ["State", "Sovereignty", "Law", "Liberty"]),
                ("Theory", "Forms of Government", ["Monarchy", "Democracy", "Dictatorship"])
            ],
            "Psychology": [
                ("Introduction", "The Subject Matter of Psychology", ["Definition", "Scope"]),
                ("Biological", "Biological Bases of Behaviour", ["Nervous System"])
            ],
            "Sociology": [
                ("Introduction", "Definition of Sociology", ["Relationship with other Social Sciences"]),
                ("Basic Concepts", "Social Groups", ["Primary and Secondary"])
            ]
        },
        12: {
            "Mathematics": [
                ("Calculus", "Differentiation", ["Chain Rule", "Logarithmic Diff", "Second Order Derivatives"]),
                ("Calculus", "Integration", ["Substitution", "Partial Fractions", "Definite Integrals"]),
                ("Algebra", "Matrices and Determinants", ["Inverse of Matrix", "Cramer's Rule"]),
                ("Probability", "Conditional Probability", ["Bayes' Theorem", "Bernoulli Trials"])
            ],
            "Physics": [
                ("Electricity", "Electrostatics", ["Gauss' Law", "Electric Flux", "Capacitances"]),
                ("Electricity", "Current Electricity", ["Kirchhoff's Laws", "Potentiometer"]),
                ("Electronics", "Semiconductor Devices", ["Logic Gates", "P-N Junction"]),
                ("Optics", "Wave Optics", ["Interference", "Diffraction", "Huygens' Principle"])
            ],
            "Chemistry": [
                ("Organic", "Alcohols and Phenols", ["Mechanism of Dehydration", "Acidity"]),
                ("Organic", "Aldehydes, Ketones and Carboxylic Acids", ["Nucleophilic Addition"]),
                ("Inorganic", "Coordination Compounds", ["IUPAC Nomenclature", "Werner's Theory"]),
                ("Physical", "Chemical Kinetics", ["Rate Laws", "Arrhenius Equation"])
            ],
            "Biology": [
                ("Genetics", "Principles of Inheritance", ["Mendel's Laws", "Mutation"]),
                ("Genetics", "Molecular Basis of Inheritance", ["DNA Replication", "Genetic Code"]),
                ("Biotechnology", "Principles and Processes", ["Genetic Engineering"])
            ],
            "Accounts": [
                ("Partnership", "Admission, Retirement and Death", ["Calculation of Gaining Ratio", "Goodwill"]),
                ("Company", "Issue of Shares and Debentures", ["Forfeiture", "Reissue"]),
                ("Analysis", "Cash Flow Statement", ["Operating", "Investing", "Financing Activities"])
            ],
            "Commerce": [
                ("Management", "Business Environment", ["PESTEL Analysis"]),
                ("Management", "Principles of Management", ["Fayol and Taylor"]),
                ("Marketing", "Marketing Mix", ["The 4 Ps", "Branding", "Packaging"])
            ],
            "Computer Science": [
                ("Theory", "Boolean Algebra", ["K-Maps", "Logic Gates"]),
                ("Theory", "Data Structures", ["Stacks", "Queues", "Linked Lists"]),
                ("Programming", "Inheritance and Polymorphism", ["Overloading", "Overriding"])
            ],
            "English Language": [
                ("Writing", "Proposal Writing", ["Format", "Structure"]),
                ("Grammar", "Summary Writing", ["Preciseness", "Note-making"]),
                ("Grammar", "Comprehension", ["Vocabulary", "Analysis"])
            ],
            "Literature in English": [
                ("Drama", "The Tempest", ["Act IV & V", "Resolution", "Forgiveness"]),
                ("Poetry", "Reverie", ["The Dolphins", "The Gift of India", "John Brown"]),
                ("Prose", "Echoes", ["To Build a Fire", "The Story of an Hour"])
            ],
            "History": [
                ("World History", "World War II", ["Causes", "Impact", "The Cold War"]),
                ("World History", "De-colonization", ["Africa and Southeast Asia"]),
                ("Indian History", "The Indian National Movement", ["Gandhian Era", "Partition"])
            ],
            "Political Science": [
                ("Constitution", "The Indian Constitution", ["Salient Features", "Federalism"]),
                ("Structure", "The Executive", ["President", "Prime Minister", "Governor"])
            ],
            "Sociology": [
                ("Indian Society", "The Family", ["Changing Trends", "Structure", "Kinship"]),
                ("Social Change", "Social Stratification", ["Caste", "Class"])
            ]
        }
    },
    "Maharashtra": {
        9: {
            "Mathematics": [
                ("Algebra", "Sets", ["Types of Sets", "Venn Diagrams", "Operations on Sets"]),
                ("Algebra", "Real Numbers", ["Properties of Irrational Numbers", "Surds"]),
                ("Algebra", "Polynomials", ["Remainder Theorem", "Factor Theorem"]),
                ("Algebra", "Ratio and Proportion", ["Properties of Equal Ratios"]),
                ("Geometry", "Basic Concepts", ["Distance between Points", "Betweenness"]),
                ("Geometry", "Parallel Lines", ["Interior Angle Theorem"]),
                ("Geometry", "Triangles", ["Congruence", "Properties of Inequalities"]),
                ("Geometry", "Quadrilaterals", ["Parallelogram", "Rectangle", "Rhombus"])
            ],
            "Science": [
                ("Part 1", "Laws of Motion", ["Speed", "Velocity", "Newton's Laws"]),
                ("Part 1", "Work and Energy", ["Potential and Kinetic Energy"]),
                ("Part 1", "Current Electricity", ["Ohm's Law", "Resistance"]),
                ("Part 2", "Classification of Plants", ["Thallophyta", "Bryophyta", "Pteridophyta"]),
                ("Part 2", "Energy Flow in an Ecosystem", ["Food Chain", "Food Web"]),
                ("Part 2", "Useful and Harmful Microbes", ["Lactobacilli", "Fungi"])
            ],
            "Social Science": [
                ("History", "Post World War Developments", ["Cold War", "Non-Aligned Movement"]),
                ("Political Science", "The UN", ["General Assembly", "Security Council"]),
                ("Geography", "Distributional Maps", ["Dot Method", "Isopleth Method"]),
                ("Economics", "Introduction to Economics", ["Micro vs Macro introduction"])
            ],
            "English Kumarbharati": [
                ("Unit 1", "Life", ["Poetry", "Optimism"]),
                ("Unit 2", "The Boy Who Broke The Bank", ["Speculation", "Rumours"]),
                ("Grammar", "Tenses and Types of Sentences", ["Usage in context"])
            ],
            "Marathi Aksharbharati": [
                ("Section 1", "Santavani", ["Abhanga Analysis"]),
                ("Section 2", "Vyayamache Mahatva", ["Physical Fitness"])
            ],
            "Hindi Lokbharati": [
                ("Pratham Ikai", "Chandni Raat", ["Poetry Analysis"]),
                ("Dwitiya Ikai", "Kabeer", ["Saint Literature"])
            ]
        },
        10: {
            "Mathematics": [
                ("Algebra", "Linear Equations", ["Cramer's Rule", "Graphical Method"]),
                ("Algebra", "Quadratic Equations", ["Nature of Roots", "Formula Method"]),
                ("Algebra", "Financial Planning", ["GST", "Shares and Mutual Funds"]),
                ("Algebra", "Probability", ["Sample Space", "Event Probability"]),
                ("Geometry", "Similarity", ["BPT", "Similar Triangles"]),
                ("Geometry", "Pythagoras Theorem", ["Pythagorean Triplet", "Geometric Mean"]),
                ("Geometry", "Circles", ["Tangents", "Arcs"]),
                ("Geometry", "Trigonometry", ["Identities", "Heights and Distances"])
            ],
            "Science": [
                ("Part 1", "Gravitation", ["Kepler's Laws", "Circular Motion"]),
                ("Part 1", "Periodic Classification", ["Modern Periodic Table", "Periodic Trends"]),
                ("Part 1", "Chemical Reactions", ["Types of Reactions", "Redox"]),
                ("Part 1", "Effects of Electric Current", ["Heating Effect", "Magnetic Effect"]),
                ("Part 2", "Heredity and Evolution", ["Transcription", "Translation", "Darwin's Theory"]),
                ("Part 2", "Life Processes Part 1", ["Mitosis", "Meiosis", "Respiration"]),
                ("Part 2", "Life Processes Part 2", ["Reproduction", "IVF"]),
                ("Part 2", "Environmental Management", ["Biodiversity", "Waste Management"])
            ],
            "Social Science": [
                ("History", "Historiography", ["Western vs Indian Tradition"]),
                ("History", "Applied History", ["Public History", "Heritage Management"]),
                ("Geography", "Location and Extent", ["India and Brazil Comparison"]),
                ("Geography", "Physiography and Drainage", ["Major Divisions"]),
                ("Political Science", "Working of the Constitution", ["Electoral Process", "Social Democracy"])
            ],
            "English Kumarbharati": [
                ("Unit 1", "Where the mind is without fear", ["Tagore", "Freedom"]),
                ("Unit 2", "The Thief's Story", ["Ruskin Bond", "Trust"]),
                ("Unit 3", "Night of the Scorpion", ["Ezekiel", "Superstition"]),
                ("Writing", "Expansion of Ideas", ["Proverbs", "Maxims"])
            ],
            "Marathi Aksharbharati": [
                ("Anu", "Tu jhalis mazi", ["Modern Poetry"]),
                ("Shabd", "Vyakaran", ["Samas", "Alankar"])
            ],
            "Hindi Lokbharati": [
                ("Unit 1", "Bharat Mahima", ["Patriotism"]),
                ("Unit 2", "Lakshmi", ["Values and Sensitivity"])
            ]
        }
,
        11: {
            "Physics": [
                ("Mechanics", "Units and Measurements", ["System of Units", "Dimensions", "Errors"]),
                ("Mechanics", "Motion in a Plane", ["Vector Addition/Subtraction", "Projectiles"]),
                ("Mechanics", "Laws of Motion", ["Newton's Laws", "Friction", "Non-inertial Frames"]),
                ("Properties", "Thermal Properties of Matter", ["Temperature", "Expansion", "Specific Heat"]),
                ("Optics", "Optics", ["Reflection", "Refraction", "Lenses", "Prisms"]),
                ("Electricity", "Electrostatics", ["Coulomb's Law", "Electric Field"]),
                ("Electronics", "Semiconductors", ["P-N Junction", "Logic Gates introduction"])
            ],
            "Chemistry": [
                ("Basic", "Some Basic Concepts", ["Dalton's Theory", "Mole Concept", "Stoichiometry"]),
                ("Structure", "Structure of Atom", ["Quantum Mechanics Introduction", "Orbitals"]),
                ("Bonding", "Chemical Bonding", ["VSEPR Theory", "Hybridization"]),
                ("Physical", "Redox Reactions", ["Oxidation Number", "Balancing"]),
                ("Physical", "Equilibrium", ["Le-Chatelier's Principle", "pH Scale"]),
                ("Organic", "Basics of Organic Chemistry", ["Nomenclature", "Isomerism", "Purification"])
            ],
            "Mathematics": [
                ("Part 1", "Sets and Relations", ["Cartesian Product", "Venn Diagrams"]),
                ("Part 1", "Trigonometry", ["Compound Angles", "Multiple Angles"]),
                ("Part 1", "Straight Line", ["Slope", "Various forms of Equation"]),
                ("Part 2", "Complex Numbers", ["Properties of Iota", "Argand Diagram"]),
                ("Part 2", "Sequence and Series", ["AP and GP Concepts"]),
                ("Part 2", "Limits and Continuity", ["Standard Limits", "Piecewise Functions"])
            ],
            "Biology": [
                ("Diversity", "Living World", ["Classification", "Taxonomy"]),
                ("Structure", "Cell Structure and Organization", ["Biomolecules", "Cell Division"]),
                ("Physiology", "Plant Water Relations", ["Osmosis", "Plasmolysis"]),
                ("Physiology", "Human Nutrition", ["Digestion", "Absorption"])
            ],
            "Book-keeping and Accountancy": [
                ("Basic", "Introduction to Book-keeping", ["Accounting Concepts", "Standards"]),
                ("Double Entry", "Fundamentals", ["Golden Rules", "Journal", "Ledger"]),
                ("Books", "Subsidiary Books", ["Cash Book", "Petty Cash"]),
                ("Recording", "Final Accounts of Proprietary Concern", ["Trading", "P&L", "Balance Sheet"])
            ],
            "OCM": [
                ("Introduction", "Business Environment", ["Social Responsibility"]),
                ("Services", "Business Services", ["Banking", "Insurance", "Warehousing"]),
                ("Management", "Forms of Business Organizations", ["Co-operative Society", "Company"])
            ],
            "Economics": [
                ("Basic", "Basic Concepts in Economics", ["Want", "Utility"]),
                ("Micro", "Money", ["Evolution", "Functions"]),
                ("Macro", "Partition Values", ["Quartiles", "Deciles", "Percentiles"]),
                ("Indian", "Economy of Maharashtra", ["Agriculture", "Industry", "Services"])
            ],
            "Secretarial Practice (SP)": [
                ("Secretary", "Introduction to Secretary", ["Types", "Qualifications"]),
                ("Company", "Joint Stock Company", ["Features", "Formation"]),
                ("Capital", "Sources of Business Finance", ["Owned vs Borrowed Capital"])
            ],
            "English Yuvakbharati": [
                ("Section 1", "Being Neighborly", ["Relationships", "Socializing"]),
                ("Section 1", "On To The Summit", ["Tenzing Norgay", "Achievement"]),
                ("Section 2", "The Sower", ["Poetry", "Hard work"]),
                ("Grammar", "Tenses and Clauses", ["Transformation", "Synthesis"])
            ],
            "Marathi Yuvakbharati": [
                ("Vibhag 1", "Mamoo", ["Character Sketch"]),
                ("Vibhag 2", "Pranarsai", ["Environment Awareness"])
            ],
            "Hindi Yuvakbharati": [
                ("Unit 1", "Prerna", ["Values"]),
                ("Unit 2", "Laghukathayen", ["Story Telling"])
            ],
            "History": [
                ("Introduction", "Between the World Wars", ["Rise of Dictatorship", "Economic Depression"]),
                ("Indian", "Nationalist Movement", ["Gandhian Era", "Non-Cooperation"]),
                ("World", "De-colonisation in Asia", ["India's Independence"])
            ],
            "Political Science": [
                ("State", "The State", ["Nation and Features", "Sovereignty", "Nationalism"]),
                ("Concepts", "Liberty and Rights", ["Fundamental Rights in India"])
            ],
            "Sociology": [
                ("Modern Society", "Industrialization", ["Impact on family", "Urbanization"]),
                ("Social Change", "Culture and Socialization", ["Agents of Socialization"])
            ],
            "Geography": [
                ("Geomorphology", "Earth Movements", ["Folding", "Faulting"]),
                ("Climatology", "Precipitation", ["Types of Rainfall"]),
                ("Physical", "Oceans", ["Relief of Ocean Floor"])
            ],
            "Psychology": [
                ("Basic", "What is Psychology?", ["History", "Schools of Thought"]),
                ("Biological", "Biological Bases of Behaviour", ["Brain", "Neurons"])
            ]
        },
        12: {
            "Physics": [
                ("Dynamics", "Rotational Dynamics", ["Circular Motion", "Moment of Inertia", "Torque"]),
                ("Fluids", "Mechanical Properties of Fluids", ["Pressure", "Surface Tension", "Viscosity"]),
                ("Thermodynamics", "Thermodynamics", ["Laws of Thermo", "Heat Engines", "Refrigerators"]),
                ("Oscillations", "Oscillations", ["Simple Harmonic Motion", "Pendulum"]),
                ("Optics", "Wave Optics", ["Interference", "Diffraction", "Polarization"]),
                ("Electricity", "Electrostatics", ["Gauss's Law", "Capacitors"]),
                ("Modern Physics", "Structure of Atoms and Nuclei", ["Bohr's Model", "Radioactivity"])
            ],
            "Chemistry": [
                ("Solid State", "Solid State", ["Crystal Lattices", "Packing Efficiency", "Defects"]),
                ("Physical", "Solutions", ["Raoult's Law", "Colligative Properties"]),
                ("Physical", "Ionic Equilibria", ["Acids and Bases", "Buffer Solutions", "Solubility"]),
                ("Inorganic", "Coordination Compounds", ["Nomenclature", "Isomerism", "VBT", "CFT"]),
                ("Organic", "Alcohols, Phenols and Ethers", ["Properties", "Reactions"]),
                ("Organic", "Halogen Derivatives", ["SN1 and SN2 Mechanisms", "Reactions of Haloarenes"])
            ],
            "Mathematics": [
                ("Part 1", "Mathematical Logic", ["Truth Tables", "Logical Connectives"]),
                ("Part 1", "Matrices", ["Inverse of Matrix", "Cramer's Rule"]),
                ("Part 1", "Trigonometric Functions", ["General Solution", "Properties of Triangle"]),
                ("Part 2", "Differentiation", ["Chain Rule", "Logarithmic Differentiation"]),
                ("Part 2", "Integration", ["Indefinite and Definite Integration"]),
                ("Part 2", "Probability Distributions", ["Binomial and Poisson Distribution"])
            ],
            "Biology": [
                ("Genetics", "Inheritance and Variation", ["Mendel's Laws", "DNA Structure"]),
                ("Physiology", "Plant Water Relation", ["Absorption", "Transpiration"]),
                ("Physiology", "Respiration and Circulation", ["Human Heart", "Mechanism of Breathing"]),
                ("Health", "Human Health and Diseases", ["Immunity", "AIDS", "Cancer"])
            ],
            "Book-keeping and Accountancy": [
                ("Partnership", "Partnership Final Accounts", ["Adjustments", "Balance Sheet"]),
                ("Partnership", "Reconstitution of Partnership", ["Admission", "Retirement", "Death"]),
                ("Company", "Company Accounts", ["Issue of Shares", "Forfeiture"]),
                ("Analysis", "Analysis of Financial Statements", ["Ratio Analysis", "Cash Flow"])
            ],
            "OCM": [
                ("Management", "Principles of Management", ["Fayol's Principles", "Taylor's Scientific Management"]),
                ("Functions", "Functions of Management", ["Planning", "Organizing", "Staffing", "Directing"]),
                ("Entrepreneurship", "Entrepreneurship Development", ["Qualities of Entrepreneur"]),
                ("Marketing", "Marketing", ["Mix", "Functions", "Importance"])
            ],
            "Economics": [
                ("Micro", "Introduction to Microeconomics", ["Scope", "Features"]),
                ("Micro", "Utility Analysis", ["Total and Marginal Utility"]),
                ("Macro", "National Income", ["GDP Concept", "Measurement Methods"]),
                ("Macro", "Public Finance in India", ["Budget", "Public Expenditure"])
            ],
            "Secretarial Practice (SP)": [
                ("Finance", "Sources of Corporate Finance", ["Owned vs Borrowed"]),
                ("Issue", "Issue of Shares", ["Methods", "Procedure"]),
                ("Meetings", "Company Meetings", ["Annual General Meeting", "Extra-ordinary GM"])
            ],
            "English Yuvakbharati": [
                ("Section 1", "An Astrologer's Day", ["R.K. Narayan", "Irony"]),
                ("Section 1", "The New Dress", ["Virginia Woolf", "Stream of Consciousness"]),
                ("Section 2", "Song of the Open Road", ["Whitman", "Freedom"]),
                ("Writing", "Statement of Purpose", ["Drafting", "Applications"])
            ],
            "Marathi Yuvakbharati": [
                ("Vibhag 1", "Vegavashata", ["Moral Values"]),
                ("Vibhag 2", "Rojamatit", ["Farmer's Life"])
            ],
            "Hindi Yuvakbharati": [
                ("Unit 1", "Nav Nirman", ["Poetry"]),
                ("Unit 2", "Nirala Bhai", ["Life Sketch"])
            ],
            "History": [
                ("Renaissance", "Renaissance in Europe", ["Impact on Science and Art"]),
                ("Modern", "India: De-colonisation to Integration", ["Sardar Patel", "Junagarh", "Hyderabad"]),
                ("Contemporary", "World since 1991", ["Bipolarity to Multipolarity"])
            ],
            "Political Science": [
                ("Contemporary", "World since 1991", ["Globalisation", "UN's Role"]),
                ("India", "National Integration", ["Threats", "Constitutional Measures"]),
                ("Issues", "Environment and Sustainability", ["Global Challenges"])
            ],
            "Sociology": [
                ("Structure", "Introduction to Indian Society", ["Unity in Diversity"]),
                ("Problems", "Social Problems in India", ["Casteism", "Communalism", "Gender Inequality"])
            ],
            "Geography": [
                ("Human", "Population Part 1", ["Distribution", "Density"]),
                ("Human", "Human Settlements", ["Rural and Urban Settlements"]),
                ("Regional", "Regional Development", ["Planning", "Case Studies"])
            ],
            "Psychology": [
                ("Intelligence", "Intelligence", ["Theories", "Measurement"]),
                ("Personality", "Personality", ["Types", "Factors influencing Personality"]),
                ("Mental Health", "Mental Health", ["Stress Management", "Well-being"])
            ]
        }
    },
    "UP_Board": {
        9: {
            "Mathematics": [
                ("Number System", "Number Systems", ["Rational Numbers", "Irrational Numbers"]),
                ("Algebra", "Polynomials", ["Factors", "Coefficients"])
            ],
            "Science": [
                ("Chemistry", "Matter in Our Surroundings", ["States of Matter"]),
                ("Biology", "Fundamental Unit of Life", ["Cell Organelles"])
            ]
        },
        10: {
            "Mathematics": [
                ("Algebra", "Polynomials", ["Relationship between zeros and coefficients"]),
                ("Trigonometry", "Introduction", ["Ratios", "Identities"])
            ],
            "Science": [
                ("Chemistry", "Acids, Bases and Salts", ["Indicators", "pH Scale"]),
                ("Biology", "Life Processes", ["Nutrition", "Respiration"]),
                ("Physics", "Light", ["Reflection", "Refraction"])
            ]
        },
        11: {
            "Physics": [
                ("Mechanics", "Units and Measurements", ["Dimensional Analysis"]),
                ("Kinematics", "Motion in a Straight Line", ["Acceleration"])
            ],
            "Chemistry": [
                ("Basic", "Basic Concepts", ["Scientific Notation", "Mole Concept"])
            ]
        },
        12: {
            "Physics": [
                ("Electrostatics", "Electric Charge", ["Coulomb's Law"]),
                ("Current", "Electricity", ["Ohm's Law", "Kirchhoff's Laws"])
            ],
            "Chemistry": [
                ("Solutions", "Types of Solutions", ["Raoult's Law"]),
                ("Kinetics", "Chemical Kinetics", ["Rate of reaction"])
            ]
        }
    }
}
