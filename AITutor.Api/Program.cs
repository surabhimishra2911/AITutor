using Microsoft.EntityFrameworkCore;
using AITutor.Api.Data;
using AITutor.Api.Models;
using AITutor.Shared.Models;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();
builder.Services.AddHttpClient();

// EF Core SQLite
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection") ?? "Data Source=aitutor.db";
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite(connectionString));

var app = builder.Build();

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

if (!app.Environment.IsDevelopment())
{
    app.UseHttpsRedirection();
}

app.MapGet("/", () => "AITutor API is running!");



// --- API Endpoints ---

// Boards
app.MapGet("/api/boards", async (AppDbContext db) =>
    await db.Boards.Select(b => new BoardDto { Id = b.Id, Name = b.Name, Website = b.Website }).ToListAsync());

// Syllabus Explorer
app.MapGet("/api/syllabus/{board}/{grade}/{subject}", async (string board, int grade, string subject, AppDbContext db) =>
{
    var entries = await db.Syllabus
        .Where(s => s.BoardId == board && s.Grade == grade && s.Subject == subject)
        .OrderBy(s => s.UnitNumber)
        .ThenBy(s => s.ChapterNumber)
        .ToListAsync();

    if (!entries.Any()) return Results.NotFound();

    var syllabusDto = new SyllabusDto
    {
        Subject = subject,
        TextbookName = entries.First().TextbookName,
        Units = entries.GroupBy(u => new { u.UnitNumber, u.UnitName, u.Weightage })
            .Select(u => new UnitDto
            {
                Number = u.Key.UnitNumber,
                Name = u.Key.UnitName,
                Weightage = u.Key.Weightage,
                Chapters = u.Select(c =>
                {
                    var firstTopic = db.Topics.Where(t => t.SyllabusEntryId == c.Id).OrderBy(t => t.Order).FirstOrDefault();
                    return new ChapterDto
                    {
                        Number = c.ChapterNumber,
                        Name = c.ChapterName,
                        Topics = db.Topics.Where(t => t.SyllabusEntryId == c.Id).OrderBy(t => t.Order).Select(t => t.Name).ToList(),
                        EstimatedHours = firstTopic?.EstimatedHours ?? 1,
                        Difficulty = firstTopic?.Difficulty ?? "medium"
                    };
                }).ToList()
            }).ToList()
    };

    return Results.Ok(syllabusDto);
});

// Profiles
app.MapGet("/api/profile", async (string deviceId, AppDbContext db) =>
{
    var profile = await db.Profiles.FindAsync(deviceId);
    if (profile == null) return Results.NotFound();
    
    return Results.Ok(new StudentProfileDto
    {
        DeviceId = profile.DeviceId,
        Board = profile.Board,
        ClassLevel = profile.ClassLevel,
        Subject = profile.Subject,
        Chapter = profile.Chapter,
        UpdatedAt = profile.UpdatedAt
    });
});

app.MapPost("/api/profile", async (StudentProfileDto dto, AppDbContext db) =>
{
    var profile = await db.Profiles.FindAsync(dto.DeviceId);
    if (profile == null)
    {
        profile = new StudentProfile { DeviceId = dto.DeviceId };
        db.Profiles.Add(profile);
    }
    
    profile.Board = dto.Board;
    profile.ClassLevel = dto.ClassLevel;
    profile.Subject = dto.Subject;
    profile.Chapter = dto.Chapter;
    profile.UpdatedAt = DateTimeOffset.Now;

    await db.SaveChangesAsync();
    return Results.Ok();
});

// Progress
app.MapGet("/api/progress", async (string deviceId, AppDbContext db) =>
{
    var progress = await db.Progress.FindAsync(deviceId);
    if (progress == null) return Results.NotFound();

    return Results.Ok(new ProgressSnapshotDto
    {
        DeviceId = progress.DeviceId,
        QuestionsAsked = progress.QuestionsAsked,
        ChaptersVisitedJson = progress.ChaptersVisitedJson,
        LastActivityLabel = progress.LastActivityLabel,
        UpdatedAt = progress.UpdatedAt
    });
});

app.MapPost("/api/progress", async (ProgressSnapshotDto dto, AppDbContext db) =>
{
    var progress = await db.Progress.FindAsync(dto.DeviceId);
    if (progress == null)
    {
        progress = new ProgressSnapshot { DeviceId = dto.DeviceId };
        db.Progress.Add(progress);
    }

    progress.QuestionsAsked = dto.QuestionsAsked;
    progress.ChaptersVisitedJson = dto.ChaptersVisitedJson;
    progress.LastActivityLabel = dto.LastActivityLabel;
    progress.UpdatedAt = DateTimeOffset.Now;

    await db.SaveChangesAsync();
    return Results.Ok();
});

// --- Proxy Endpoints (to Python backend) ---

// Registration
app.MapPost("/api/auth/register", async (StudentProfileDto dto, HttpClient http) =>
{
    try
    {
        var response = await http.PostAsJsonAsync("http://localhost:8000/api/auth/register", dto);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<StudentProfileDto>());
        }
        var errorBody = await response.Content.ReadAsStringAsync();
        return Results.Problem(errorBody, statusCode: (int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// Login
app.MapPost("/api/auth/login", async (AuthRequestDto req, HttpClient http) =>
{
    try
    {
        var response = await http.PostAsJsonAsync("http://localhost:8000/api/auth/login", req);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<StudentProfileDto>());
        }
        var errorBody = await response.Content.ReadAsStringAsync();
        return Results.Problem(errorBody, statusCode: (int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// Subjects
app.MapGet("/api/subjects", async (string board, int grade, HttpClient http) =>
{
    try
    {
        var response = await http.GetAsync($"http://localhost:8000/api/subjects?board={board}&grade={grade}");
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<List<string>>());
        }
        return Results.StatusCode((int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// Translation
app.MapPost("/api/translate", async (TranslateRequestDto req, HttpClient http) =>
{
    try
    {
        var response = await http.PostAsJsonAsync("http://localhost:8000/api/translate", req);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<object>());
        }
        return Results.StatusCode((int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// TTS
app.MapPost("/api/tts", async (TTSRequestDto req, HttpClient http) =>
{
    try
    {
        var response = await http.PostAsJsonAsync("http://localhost:8000/api/tts", req);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<object>());
        }
        return Results.StatusCode((int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// LangGraph Agent Tutor
app.MapPost("/api/tutor/agent", async (ChatRequestDto req, HttpClient http) =>
{
    try
    {
        // Proxy to Python FastAPI Backend
        var pythonBackendUrl = "http://localhost:8000/api/tutor/agent";
        var response = await http.PostAsJsonAsync(pythonBackendUrl, req);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<ChatResponseDto>());
        }
        return Results.StatusCode((int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// Dedicated Quiz Generation
app.MapPost("/api/quiz/generate", async (ChatRequestDto req, HttpClient http) =>
{
    try
    {
        // Proxy to Python FastAPI Backend
        var pythonBackendUrl = "http://localhost:8000/api/quiz/generate";
        var response = await http.PostAsJsonAsync(pythonBackendUrl, req);
        if (response.IsSuccessStatusCode)
        {
            return Results.Ok(await response.Content.ReadFromJsonAsync<List<QuizQuestion>>());
        }
        return Results.StatusCode((int)response.StatusCode);
    }
    catch (Exception ex)
    {
        return Results.Problem(ex.Message);
    }
});

// Tutor Chat (Legacy/RAG Bridge)
app.MapPost("/api/tutor/chat", async (ChatRequestDto req, AppDbContext db) =>
{
    string reply = "";
    // 1. Call Python RAG Bridge
    string pythonPath = "/Users/surabhi.mishra/RiderProjects/AITutor/rag/venv/bin/python3";
    string scriptPath = "/Users/surabhi.mishra/RiderProjects/AITutor/rag/rag_bridge.py";
    string? openAiKey = Environment.GetEnvironmentVariable("OPENAI_API_KEY");
    
    var startInfo = new System.Diagnostics.ProcessStartInfo
    {
        FileName = pythonPath,
        Arguments = $"\"{scriptPath}\" \"{req.Message}\" \"{req.Board}\" {req.ClassLevel} \"{req.Subject}\" \"{req.Chapter}\" \"{openAiKey ?? "MOCK"}\"",
        RedirectStandardOutput = true,
        UseShellExecute = false,
        CreateNoWindow = true
    };

    string resultJson = "";
    using (var process = System.Diagnostics.Process.Start(startInfo))
    {
        if (process != null)
        {
            resultJson = await process.StandardOutput.ReadToEndAsync();
            await process.WaitForExitAsync();
        }
    }

    try 
    {
        var result = System.Text.Json.JsonSerializer.Deserialize<System.Text.Json.Nodes.JsonObject>(resultJson);
        string? replyText = result?["reply"]?.ToString() ?? result?["prompt"]?.ToString();
        reply = replyText ?? "Error generating response.";
    }
    catch (Exception ex)
    {
        reply = $"[System Error] Failed to route to {req.Board} specific content: {ex.Message}";
    }

    return Results.Ok(new ChatResponseDto
    {
        Reply = reply,
        At = DateTimeOffset.Now
    });
});

// Ensure database is created and seeded
using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
    db.Database.EnsureCreated();

    if (!db.Boards.Any())
    {
        db.Boards.AddRange(new[]
        {
            new Board { Id = "CBSE", Name = "CBSE Board", Country = "India", Website = "https://cbse.gov.in" },
            new Board { Id = "ICSE", Name = "ICSE Board", Country = "India", Website = "https://cisce.org" },
            new Board { Id = "Maharashtra", Name = "Maharashtra Board", Country = "India", Website = "https://mahahsscboard.in" },
            new Board { Id = "UP_Board", Name = "UP Board", Country = "India", Website = "https://upmsp.edu.in" }
        });

        // Seed CBSE Grade 10 Math
        var unit2Ch4Id = 4;
        db.Syllabus.Add(new SyllabusEntry
        {
            Id = unit2Ch4Id, BoardId = "CBSE", Grade = 10, Subject = "Mathematics",
            UnitNumber = 2, UnitName = "Algebra", Weightage = "20 marks",
            ChapterNumber = 4, ChapterName = "Quadratic Equations", TextbookName = "NCERT Mathematics Class 10"
        });
        
        db.Topics.AddRange(new[]
        {
            new Topic { Id = 101, SyllabusEntryId = unit2Ch4Id, Name = "Nature of Roots", Order = 2, EstimatedHours = 2, Difficulty = "medium" }
        });

        db.Content.Add(new Content
        {
            Id = "cbse_10_math_ch4_p73",
            TopicId = 101,
            ContentType = "textbook",
            ContentText = "The discriminant D = b^2 - 4ac determines the nature of roots. If D > 0, roots are real and distinct. If D = 0, roots are real and equal. If D < 0, roots are imaginary.",
            PageNumber = 73,
            SourceFile = "ncert_math_10.pdf"
        });

        // Seed ICSE Grade 10 Math
        var icseMathId = 10;
        db.Syllabus.Add(new SyllabusEntry
        {
            Id = icseMathId, BoardId = "ICSE", Grade = 10, Subject = "Mathematics",
            UnitNumber = 1, UnitName = "Commercial Mathematics", Weightage = "12 marks",
            ChapterNumber = 1, ChapterName = "GST", TextbookName = "Concise Mathematics Class 10 ICSE"
        });

        db.SaveChanges();
    }
}

app.Run();
