using System;
using System.Collections.Generic;
using System.Linq;
using AITutor.Shared.Models;


namespace AITutor.Shared.Services;

public class AppState
{
    private readonly ApiService _api;
    public event Action? OnChange;
    public void NotifyStateChanged() => OnChange?.Invoke();
    public string DeviceId { get; private set; } = string.Empty;

    public AppState(ApiService api)
    {
        _api = api;
        _api.OnUnauthorized += Logout;
    }

    // --- Modern UI State ---
    public string CurrentScreen { get; set; } = "welcome";
    public string SelectedTab { get; set; } = "home"; // home, quiz, exercise, settings
    private bool? _isOnboardedOverride;
    public bool IsOnboarded 
    { 
        get => _isOnboardedOverride ?? (!string.IsNullOrEmpty(Board) && ClassLevel > 0);
        set => _isOnboardedOverride = value;
    }
    public string ThemeClass => ClassLevel >= 11 ? "theme-11-12" : "";
    public List<string> SelectedSubjects { get; private set; } = new();
    public List<string> BoardSubjects { get; private set; } = new();
    
    public bool IsLoggedIn { get; private set; }
    public string? Email { get; private set; }
    public string? Pin { get; private set; }
    
    public SyllabusDto? Syllabus { get; private set; }
    public List<BoardDto> AvailableBoards { get; private set; } = new();
    public string? PendingPrompt { get; set; }

    // --- Localization ---
    private string _preferredLanguage = "en";
    public string PreferredLanguage 
    { 
        get => _preferredLanguage; 
        set 
        {
            if (_preferredLanguage != value)
            {
                _preferredLanguage = value;
                _ = TranslateChatHistoryAsync();
                NotifyStateChanged();
            }
        }
    }
    public int ProgressPercent => Syllabus?.Units.SelectMany(u => u.Chapters).Count(c => ChaptersVisited.Contains(c.Name)) ?? 0;
    public List<string> TopWeakTopics => Syllabus?.Units.SelectMany(u => u.Chapters)
        .Where(c => !ChaptersVisited.Contains(c.Name))
        .Select(c => c.Name)
        .Take(3).ToList() ?? new();

    public async Task InitializeAsync(string deviceId)
    {
        DeviceId = deviceId;
        Console.WriteLine($"[AppState] Initializing for DeviceId: {DeviceId}");
        
        AvailableBoards = await _api.GetBoardsAsync();

        // No longer loading guest profile automatically.
        // Authentication will handle loading the correct profile.
        
        Console.WriteLine("[AppState] Initialization complete.");
    }

    public async Task LoadSyllabusAsync()
    {
        if (string.IsNullOrEmpty(Board) || string.IsNullOrEmpty(Subject))
        {
            Console.WriteLine("[AppState] Skipping syllabus load: Board or Subject is missing.");
            return;
        }

        Console.WriteLine($"[AppState] Loading syllabus for {Board} Class {ClassLevel} {Subject}...");
        Syllabus = await _api.GetSyllabusAsync(Board, ClassLevel, Subject);
        
        // FAIL-SAFE: Create mock syllabus if missing
        if (Syllabus == null)
        {
            Console.WriteLine("[AppState] Syllabus not found. Creating mock syllabus.");
            var chapters = new[] { "Introduction", "Core Concepts", "Advanced Topics" };
            
            Syllabus = new SyllabusDto
            {
                Subject = Subject,
                TextbookName = "Standard Curriculum",
                Units = new List<UnitDto>
                {
                    new UnitDto
                    {
                        Number = 1,
                        Name = "Fundamental Unit",
                        Chapters = chapters.Select((c, i) => new ChapterDto 
                        { 
                            Number = i + 1, 
                            Name = c, 
                            Topics = new List<string> { "Key Concept 1", "Key Concept 2" } 
                        }).ToList()
                    }
                }
            };
        }
        
        Console.WriteLine($"[AppState] Syllabus loaded (Source: {(Syllabus.TextbookName == "Standard Curriculum" ? "Fallback" : "API")}).");
    }

    public async Task LoadBoardSubjectsAsync()
    {
        if (string.IsNullOrEmpty(Board) || ClassLevel == 0) return;
        Console.WriteLine($"[AppState] Loading subjects for {Board} Class {ClassLevel}...");
        
        var allSubjects = await _api.GetSubjectsAsync(Board, ClassLevel);
        
        // FAIL-SAFE: If API returns empty (likely DB issue), use hardcoded fallback
        if (!allSubjects.Any())
        {
            Console.WriteLine("[AppState] API returned no subjects. Fallback depends on user selection.");
            allSubjects = new List<string>(); // No hardcoded bias
        }
        
        // Filter by stream for grades 11-12
        if (ClassLevel >= 11 && !string.IsNullOrEmpty(Stream))
        {
            BoardSubjects = FilterSubjectsByStream(allSubjects);
        }
        else
        {
            BoardSubjects = allSubjects;
        }
    }
    
    private List<string> FilterSubjectsByStream(List<string> allSubjects)
    {
        var streamSubjects = Stream switch
        {
            "Science" => new[] { 
                "Physics", "Chemistry", "Mathematics", "Biology", "Computer Science", 
                "English", "Hindi", "English Language", "Literature in English",
                "English Core", "English Yuvakbharati", "Informatics Practices", "Physical Education" 
            },
            "Commerce" => new[] { 
                "Accountancy", "Business Studies", "Economics", "Mathematics", 
                "English", "Hindi", "Accounts", "Commerce", "English Language", "Literature in English",
                "English Core", "English Yuvakbharati", "Book-keeping and Accountancy", "OCM", 
                "Informatics Practices", "Physical Education" 
            },
            "Arts" => new[] { 
                "History", "Geography", "Political Science", "Economics", 
                "English", "Hindi", "Sociology", "Psychology", "English Language", "Literature in English",
                "English Core", "English Yuvakbharati", "Informatics Practices", "Physical Education" 
            },
            _ => Array.Empty<string>()
        };
        
        return allSubjects.Where(s => streamSubjects.Contains(s)).ToList();
    }
    
    public async Task UpdateStreamAsync(string stream)
    {
        Stream = stream;
        await LoadBoardSubjectsAsync();
    }


    public string Board { get; private set; } = "";
    public int ClassLevel { get; private set; } = 0;
    public string Stream { get; private set; } = ""; // Science, Commerce, Arts
    private string _subject = "";
    public string Subject 
    { 
        get => _subject; 
        set 
        {
            if (_subject != value)
            {
                _subject = value;
                // Auto-detect Hindi subject for native experience
                if (!string.IsNullOrEmpty(value) && value.ToLower().Contains("hindi"))
                {
                    PreferredLanguage = "hi";
                }
                NotifyStateChanged();
            }
        }
    }
    private string _chapter = "";
    public string Chapter 
    { 
        get => _chapter; 
        set 
        {
            if (_chapter != value)
            {
                _chapter = value;
                NotifyStateChanged();
            }
        }
    }
    private string _topic = "";
    public string Topic 
    { 
        get => _topic; 
        set 
        {
            if (_topic != value)
            {
                _topic = value;
                NotifyStateChanged();
            }
        }
    }
    public string? LastTopic { get => Topic; set => Topic = value ?? ""; }
    public string? LastModule { get; set; }
    public bool HasSeenHomeTutorial { get; set; }
    public int DailyGoalProgress => Math.Min(100, (QuestionsAsked * 100) / 10);

    // ---------------------------
    // Tutor + Progress (mock MVP)
    // ---------------------------
    private readonly Dictionary<string, List<ChatMessage>> _contextualChats = new();
    private string CurrentContextKey => $"{Subject}|{Chapter}|{Topic}";

    public List<ChatMessage> Chat
    {
        get
        {
            var key = CurrentContextKey;
            if (!_contextualChats.ContainsKey(key))
            {
                _contextualChats[key] = new List<ChatMessage>();
            }
            return _contextualChats[key];
        }
    }
    public int QuestionsAsked { get; private set; } = 0;
    public DateTimeOffset? LastActivityAt { get; private set; }
    public string LastActivityLabel { get; private set; } = "—";
    public HashSet<string> ChaptersVisited { get; } = new();
    public HashSet<string> ExplainedTopics { get; } = new();

    public IEnumerable<int> Classes => new[] { 9, 10, 11, 12 };
    public IEnumerable<string> Boards => AvailableBoards.Any() ? AvailableBoards.Select(b => b.Id) : new[] { "CBSE", "ICSE" };
    public IEnumerable<string> Subjects => BoardSubjects;
    public IEnumerable<string> Chapters => Syllabus?.Units.SelectMany(u => u.Chapters).Select(c => c.Name) ?? Enumerable.Empty<string>();

    public async Task LogChapterVisitAsync()
    {
        if (!string.IsNullOrWhiteSpace(Chapter))
        {
            ChaptersVisited.Add($"{Subject} • {Chapter}");
            await SyncProgressAsync();
        }
    }

    public async Task AddUserMessageAsync(string text)
    {
        if (string.IsNullOrWhiteSpace(text)) return;
        Chat.Add(new ChatMessage(ChatRole.User, text.Trim(), DateTimeOffset.Now));
        QuestionsAsked++;
        LastActivityAt = DateTimeOffset.Now;
        LastActivityLabel = "Asked a question";
        
        await LogChapterVisitAsync();

        // Get AI Response from Backend
        var response = await _api.SendChatMessageAsync(new Shared.Models.ChatRequestDto
        {
            DeviceId = DeviceId,
            Message = text,
            Board = Board,
            ClassLevel = ClassLevel,
            Subject = Subject,
            Chapter = Chapter,
            Language = PreferredLanguage
        });

        ChatMessage? aiMsg = null;
        if (response != null)
        {
            aiMsg = AddAssistantMessage(response.Reply);
        }
        else
        {
            aiMsg = AddAssistantMessage("Sorry, I'm having trouble connecting to the tutor service.");
        }

        // Auto-translate if needed
        if (aiMsg != null && PreferredLanguage != "en")
        {
            await TranslateMessageAsync(aiMsg, PreferredLanguage);
        }
    }

    private async Task TranslateMessageAsync(ChatMessage msg, string lang)
    {
        if (msg.TranslationLanguage == lang) return; // Already translated to this language
        
        try
        {
            msg.TranslatedText = await _api.TranslateAsync(msg.Text, lang);
            msg.TranslationLanguage = lang;
            NotifyStateChanged();
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[AppState] Translation error: {ex.Message}");
        }
    }

    public async Task TranslateChatHistoryAsync()
    {
        if (PreferredLanguage == "en") return;

        var assistantMessages = Chat.Where(m => m.Role == ChatRole.Assistant).ToList();
        foreach (var msg in assistantMessages)
        {
            // Run in background but sequential to avoid hammering API
            await TranslateMessageAsync(msg, PreferredLanguage);
        }
    }

    public ChatMessage AddAssistantMessage(string text)
    {
        var msg = new ChatMessage(ChatRole.Assistant, text.Trim(), DateTimeOffset.Now);
        Chat.Add(msg);
        LastActivityAt = DateTimeOffset.Now;
        LastActivityLabel = "Tutor response";
        NotifyStateChanged();
        return msg;
    }

    public async Task<bool> RegisterAccountAsync(string email, string pin)
    {
        Email = email;
        Pin = pin;
        
        // Reset state for a fresh registration
        Board = "";
        ClassLevel = 0;
        Subject = "";
        Chapter = "";
        IsLoggedIn = false;

        var profile = new StudentProfileDto
        {
            DeviceId = DeviceId,
            Email = email,
            Pin = pin,
            SelectedSubjects = SelectedSubjects
        };

        var result = await _api.RegisterAsync(profile);
        if (result != null)
        {
            IsLoggedIn = true;
            Email = result.Email;
            Pin = result.Pin;
            Board = result.Board;
            ClassLevel = result.ClassLevel;
            Subject = result.Subject;
            Chapter = result.Chapter;
            SelectedSubjects = result.SelectedSubjects ?? new();
            
            CurrentScreen = "welcome"; // Go to onboarding
            NotifyStateChanged();
            return true;
        }
        return false;
    }

    public async Task<bool> LoginAsync(string email, string pin)
    {
        var result = await _api.LoginAsync(new AuthRequestDto { Email = email, Pin = pin, DeviceId = DeviceId });
        if (result != null)
        {
            IsLoggedIn = true;
            Email = result.Email;
            Pin = result.Pin;
            Board = result.Board;
            ClassLevel = result.ClassLevel;
            Subject = result.Subject;
            Chapter = result.Chapter;
            SelectedSubjects = result.SelectedSubjects ?? new();
            if (!SelectedSubjects.Any() && !string.IsNullOrEmpty(Subject))
            {
                SelectedSubjects = new List<string> { Subject };
            }
            
            Console.WriteLine($"[AppState] Loaded {SelectedSubjects.Count} subjects.");
            foreach(var s in SelectedSubjects) Console.WriteLine($" - {s}");
            
            if (!string.IsNullOrEmpty(Board) && ClassLevel > 0)
            {
                await LoadSyllabusAsync();
                
                var progress = await _api.GetProgressAsync(DeviceId);
                if (progress != null)
                {
                    QuestionsAsked = progress.QuestionsAsked;
                    LastActivityLabel = progress.LastActivityLabel;
                }
                CurrentScreen = "dashboard";
            }
            else
            {
                CurrentScreen = "welcome"; // Onboarding needed
            }

            NotifyStateChanged();
            return true;
        }
        return false;
    }

    public void Logout()
    {
        IsLoggedIn = false;
        Email = null;
        Pin = null;
        Board = "";
        ClassLevel = 0;
        Subject = "";
        Chapter = "";
        Syllabus = null;
        QuestionsAsked = 0;
        ChaptersVisited.Clear();
        CurrentScreen = "welcome";
        NotifyStateChanged();
    }

    public async Task SaveProfileAsync()
    {
        if (string.IsNullOrEmpty(DeviceId)) return;
        
        // Ensure Subject is in SelectedSubjects list
        if (!string.IsNullOrEmpty(Subject) && !SelectedSubjects.Contains(Subject))
        {
            SelectedSubjects.Add(Subject);
        }

        await _api.SaveProfileAsync(new Shared.Models.StudentProfileDto
        {
            DeviceId = DeviceId,
            Email = Email,
            Pin = Pin,
            Board = Board,
            ClassLevel = ClassLevel,
            Subject = Subject,
            Chapter = Chapter,
            SelectedSubjects = SelectedSubjects
        });
    }

    private async Task SyncProgressAsync()
    {
        if (string.IsNullOrEmpty(DeviceId)) return;
        await _api.SaveProgressAsync(new Shared.Models.ProgressSnapshotDto
        {
            DeviceId = DeviceId,
            QuestionsAsked = QuestionsAsked,
            LastActivityLabel = LastActivityLabel,
            ChaptersVisitedJson = System.Text.Json.JsonSerializer.Serialize(ChaptersVisited.ToList())
        });
    }

    public async Task UpdateBoardAsync(string board)
    {
        Board = board;
        await LoadBoardSubjectsAsync();
        await LoadSyllabusAsync();
        // Don't auto-pick subject/chapter unless they are already set or we have a clear context
        if (string.IsNullOrEmpty(Subject) && BoardSubjects.Any())
        {
             // We wait for user choice or onboarding
        }
        await SaveProfileAsync();
    }

    public async Task UpdateClassAsync(int level) 
    {
        ClassLevel = level;
        await LoadBoardSubjectsAsync();
        await LoadSyllabusAsync();
        await SaveProfileAsync();
    }

    public async Task UpdateSubjectAsync(string subject)
    {
        Subject = subject;
        if (!SelectedSubjects.Contains(subject))
        {
            SelectedSubjects.Add(subject);
        }
        await LoadSyllabusAsync();
        
        // Ensure chapter is valid for the new syllabus
        var availableChapters = Chapters.ToList();
        if (string.IsNullOrEmpty(Chapter) || !availableChapters.Contains(Chapter))
        {
            Chapter = Syllabus?.Units.FirstOrDefault()?.Chapters.FirstOrDefault()?.Name ?? (availableChapters.FirstOrDefault() ?? string.Empty);
        }
        await SaveProfileAsync();
    }

    public async Task UpdateChapterAsync(string chapter) 
    {
        Chapter = chapter;
        await SaveProfileAsync();
    }

    public async Task<List<SyllabusDto>> GetSyllabusesForSubjectsAsync(IEnumerable<string> subjects)
    {
        var tasks = subjects.Select(s => _api.GetSyllabusAsync(Board, ClassLevel, s));
        var results = await Task.WhenAll(tasks);
        return results.Where(r => r != null).Cast<SyllabusDto>().ToList();
    }

    public bool IsFirstTimeUser => ChaptersVisited.Count == 0 && QuestionsAsked == 0;

    public List<string> GetDiagnosticQuestions(string subject)
{
    return subject.ToLower() switch
    {
        "science" => new List<string> {
            "What is the SI unit of measurement for mass?",
            "Define the difference between mass and weight.",
            "How do you measure the volume of an irregular solid?",
            "What instrument is used to measure very small lengths precisely?",
            "Explain the importance of standard units in science."
        },
        "english" => new List<string> {
            "What is the main purpose of a 'metaphor' in literature?",
            "Identify the subject and predicate in this sentence: 'The cat slept.'",
            "What is an adjective?",
            "How do you write a formal letter heading?",
            "Define 'alliteration' with an example."
        },
        "hindi" or "hindi course a" or "hindi course b" => new List<string> {
            "व्याकरण में 'संज्ञा' किसे कहते हैं?",
            "काव्य में 'अलंकार' का क्या महत्व है?",
            "निम्नलिखित में से कौन सा शब्द 'तत्सम' है?",
            "पत्र लेखन में 'प्रेषक का पता' कहाँ लिखा जाता है?",
            "मुहावरे और लोकोक्ति में क्या अंतर है?"
        },
        "mathematics" or "math" or "maths" => new List<string> {
            "What is a variable in algebra?",
            "How do you find the degree of a polynomial?",
            "What is the result of (x + 2)(x - 2)?",
            "If x² = 9, what are the possible values of x?",
            "Explain what a discriminant (D) represents."
        },
        "social science" or "social studies" or "history" or "geography" or "civics" or "economics" => new List<string> {
            "What is the difference between a democracy and a monarchy?",
            "Name the three main physical divisions of India.",
            "What was the main cause of the French Revolution?",
            "Define 'Gross Domestic Product' (GDP).",
            "What are the three organs of government in India?"
        },
        _ => new List<string> {
            "How confident do you feel about this subject?",
            "Have you studied this topic before?",
            "What aspect of this subject interests you most?",
            "Do you prefer theoretical or practical learning?",
            "How much time can you dedicate to practice daily?"
        }
    };
}

public List<DiagnosticQuestion> GetDiagnosticQuiz(string subject)
{
    return subject.ToLower() switch
    {
        "science" => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("What is the SI unit of force?", 
                new[] { "Newton (N)", "Joule (J)", "Watt (W)", "Pascal (Pa)" }, 0),
            new DiagnosticQuestion("What is the formula for density?", 
                new[] { "Mass / Volume", "Mass × Volume", "Volume / Mass", "Mass + Volume" }, 0),
            new DiagnosticQuestion("Which gas do plants absorb during photosynthesis?", 
                new[] { "Carbon dioxide", "Oxygen", "Nitrogen", "Hydrogen" }, 0),
            new DiagnosticQuestion("What is the powerhouse of the cell?", 
                new[] { "Mitochondria", "Nucleus", "Ribosome", "Chloroplast" }, 0),
            new DiagnosticQuestion("What type of energy is stored in a stretched rubber band?", 
                new[] { "Potential energy", "Kinetic energy", "Thermal energy", "Chemical energy" }, 0)
        },
        "english" => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("What is a metaphor?", 
                new[] { "A comparison without using 'like' or 'as'", "A comparison using 'like' or 'as'", "An exaggeration", "A sound word" }, 0),
            new DiagnosticQuestion("Identify the verb in: 'The cat sleeps peacefully.'", 
                new[] { "sleeps", "cat", "peacefully", "The" }, 0),
            new DiagnosticQuestion("What is the plural of 'child'?", 
                new[] { "children", "childs", "childes", "child's" }, 0),
            new DiagnosticQuestion("Which word is an adjective: 'The beautiful garden blooms.'", 
                new[] { "beautiful", "garden", "blooms", "The" }, 0),
            new DiagnosticQuestion("What punctuation ends a question?", 
                new[] { "Question mark (?)", "Period (.)", "Exclamation mark (!)", "Comma (,)" }, 0)
        },
        "hindi" or "hindi course a" or "hindi course b" => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("'संज्ञा' किसे कहते हैं?", 
                new[] { "किसी व्यक्ति, स्थान या वस्तु का नाम", "क्रिया को बताने वाला शब्द", "विशेषता बताने वाला शब्द", "संज्ञा की विशेषता" }, 0),
            new DiagnosticQuestion("'अलंकार' का अर्थ क्या है?", 
                new[] { "काव्य को सुंदर बनाने वाले तत्व", "छंद का प्रकार", "व्याकरण का नियम", "शब्द का अर्थ" }, 0),
            new DiagnosticQuestion("निम्नलिखित में से कौन सा 'तत्सम' शब्द है?", 
                new[] { "सूर्य", "सूरज", "सूरत", "सूत" }, 0),
            new DiagnosticQuestion("'मुहावरा' क्या होता है?", 
                new[] { "लोकप्रिय वाक्यांश जिसका विशेष अर्थ हो", "कविता की पंक्ति", "व्याकरण का नियम", "शब्द का पर्यायवाची" }, 0),
            new DiagnosticQuestion("'क्रिया' किसे कहते हैं?", 
                new[] { "कार्य या होने का बोध कराने वाला शब्द", "नाम बताने वाला शब्द", "विशेषता बताने वाला शब्द", "स्थान बताने वाला शब्द" }, 0)
        },
        "mathematics" or "math" or "maths" => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("What is 15% of 200?", 
                new[] { "30", "25", "35", "20" }, 0),
            new DiagnosticQuestion("Solve: 2x + 5 = 15. What is x?", 
                new[] { "5", "10", "7", "3" }, 0),
            new DiagnosticQuestion("What is the area of a rectangle with length 8 cm and width 5 cm?", 
                new[] { "40 cm²", "13 cm²", "80 cm²", "26 cm²" }, 0),
            new DiagnosticQuestion("What is the value of π (pi) approximately?", 
                new[] { "3.14", "2.14", "4.14", "3.41" }, 0),
            new DiagnosticQuestion("If a triangle has angles 60° and 70°, what is the third angle?", 
                new[] { "50°", "60°", "40°", "30°" }, 0)
        },
        "social science" or "social studies" or "history" or "geography" or "civics" or "economics" => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("Who is known as the Father of the Indian Constitution?", 
                new[] { "Dr. B.R. Ambedkar", "Mahatma Gandhi", "Jawaharlal Nehru", "Sardar Patel" }, 0),
            new DiagnosticQuestion("What is the capital of India?", 
                new[] { "New Delhi", "Mumbai", "Kolkata", "Chennai" }, 0),
            new DiagnosticQuestion("Which river is known as the 'Ganga of the South'?", 
                new[] { "Godavari", "Krishna", "Kaveri", "Narmada" }, 0),
            new DiagnosticQuestion("When did India gain independence?", 
                new[] { "1947", "1950", "1942", "1945" }, 0),
            new DiagnosticQuestion("What does GDP stand for?", 
                new[] { "Gross Domestic Product", "General Development Plan", "Global Domestic Product", "Gross Development Product" }, 0)
        },
        _ => new List<DiagnosticQuestion> {
            new DiagnosticQuestion("How confident do you feel about this subject?", 
                new[] { "Very confident", "Somewhat confident", "Not very confident", "Not confident at all" }, 0),
            new DiagnosticQuestion("Have you studied this topic before?", 
                new[] { "Yes, extensively", "Yes, a little", "No, but I've heard of it", "No, never" }, 0),
            new DiagnosticQuestion("How much time can you dedicate to practice daily?", 
                new[] { "More than 1 hour", "30-60 minutes", "15-30 minutes", "Less than 15 minutes" }, 0)
        }
    };
}
}

public class DiagnosticQuestion
{
    public string Question { get; set; }
    public string[] Options { get; set; }
    public int CorrectAnswerIndex { get; set; }
    
    public DiagnosticQuestion(string question, string[] options, int correctAnswerIndex)
    {
        Question = question;
        Options = options;
        CorrectAnswerIndex = correctAnswerIndex;
    }
}


public enum ChatRole
{
    User,
    Assistant
}

public class ChatMessage
{
    public ChatRole Role { get; set; }
    public string Text { get; set; } = string.Empty;
    public DateTimeOffset At { get; set; }
    public string? TranslatedText { get; set; }
    public string? TranslationLanguage { get; set; } // The language TranslatedText is in
    public string? AudioUrl { get; set; }
    public bool IsLoadingAudio { get; set; }
    public bool IsPlaying { get; set; }
    public string? Feedback { get; set; } // "very-good", "good", "not-satisfied"

    public ChatMessage(ChatRole role, string text, DateTimeOffset at)
    {
        Role = role;
        Text = text;
        At = at;
    }
}
