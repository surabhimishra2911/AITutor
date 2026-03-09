using System;
using System.Net.Http;
using System.Net.Http.Json;
using System.Threading.Tasks;
using AITutor.Shared.Models;

namespace AITutor.Shared.Services;

public class ApiService
{
    private readonly HttpClient _http;

    public ApiService(HttpClient http)
    {
        _http = http;
    }

    public event Action? OnUnauthorized;

    public async Task<List<BoardDto>> GetBoardsAsync()
    {
        try
        {
            Console.WriteLine("[ApiService] Fetching boards...");
            var response = await _http.GetAsync("api/boards");
            
            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                Console.WriteLine("[ApiService] Unauthorized (401) fetching boards.");
                OnUnauthorized?.Invoke();
                return new();
            }
            
            if (response.IsSuccessStatusCode)
            {
                var boards = await response.Content.ReadFromJsonAsync<List<BoardDto>>();
                Console.WriteLine($"[ApiService] Found {boards?.Count ?? 0} boards.");
                return boards ?? new();
            }
            
            return new();
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Error fetching boards: {ex.Message}");
            return new();
        }
    }

    public async Task<List<string>> GetSubjectsAsync(string board, int grade)
    {
        try
        {
            var response = await _http.GetAsync($"api/subjects?board={board}&grade={grade}");
            
            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                OnUnauthorized?.Invoke();
                return new();
            }
            
            if (response.IsSuccessStatusCode)
            {
                return await response.Content.ReadFromJsonAsync<List<string>>() ?? new();
            }
            return new();
        }
        catch (Exception)
        {
            return new();
        }
    }

    public async Task<SyllabusDto?> GetSyllabusAsync(string board, int grade, string subject)
    {
        try
        {
            var response = await _http.GetAsync($"api/syllabus/{board}/{grade}/{subject}");

            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                OnUnauthorized?.Invoke();
                return null;
            }

            if (response.IsSuccessStatusCode)
            {
                return await response.Content.ReadFromJsonAsync<SyllabusDto>();
            }
            return null;
        }
        catch (Exception)
        {
            return null;
        }
    }

    public async Task<StudentProfileDto?> GetProfileAsync(string deviceId)
    {
        try
        {
            Console.WriteLine($"[ApiService] Fetching profile for {deviceId}...");
            var response = await _http.GetAsync($"api/profile?deviceId={deviceId}");

            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                Console.WriteLine("[ApiService] Unauthorized (401) fetching profile.");
                OnUnauthorized?.Invoke();
                return null;
            }

            if (response.IsSuccessStatusCode)
            {
                var profile = await response.Content.ReadFromJsonAsync<StudentProfileDto>();
                Console.WriteLine($"[ApiService] Profile {(profile != null ? "found" : "not found")}.");
                return profile;
            }
            
            if (response.StatusCode == System.Net.HttpStatusCode.NotFound)
            {
                Console.WriteLine("[ApiService] Profile not found (404).");
                return null;
            }
            
            return null;
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Error fetching profile: {ex.Message}");
            return null;
        }
    }

    public async Task SaveProfileAsync(StudentProfileDto profile)
    {
        var response = await _http.PostAsJsonAsync("api/profile", profile);
        if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
        {
            OnUnauthorized?.Invoke();
        }
    }

    public async Task<ProgressSnapshotDto?> GetProgressAsync(string deviceId)
    {
        try
        {
            Console.WriteLine($"[ApiService] Fetching progress for {deviceId}...");
            var response = await _http.GetAsync($"api/progress?deviceId={deviceId}");
            
            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                Console.WriteLine("[ApiService] Unauthorized (401) fetching progress.");
                OnUnauthorized?.Invoke();
                return null;
            }

            if (response.IsSuccessStatusCode)
            {
                var progress = await response.Content.ReadFromJsonAsync<ProgressSnapshotDto>();
                Console.WriteLine($"[ApiService] Progress {(progress != null ? "found" : "not found")}.");
                return progress;
            }
            
            if (response.StatusCode == System.Net.HttpStatusCode.NotFound)
            {
                Console.WriteLine("[ApiService] Progress not found (404).");
                return null;
            }
            
            return null;
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Error fetching progress: {ex.Message}");
            return null;
        }
    }

    public async Task SaveProgressAsync(ProgressSnapshotDto progress)
    {
        var response = await _http.PostAsJsonAsync("api/progress", progress);
        if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
        {
            OnUnauthorized?.Invoke();
        }
    }

    public async Task<ChatResponseDto?> SendChatMessageAsync(ChatRequestDto request)
    {
        // Using LangGraph agent for intelligent, adaptive tutoring
        var response = await _http.PostAsJsonAsync("api/tutor/agent", request);
        
        if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
        {
            OnUnauthorized?.Invoke();
            return null;
        }

        if (response.IsSuccessStatusCode)
        {
            return await response.Content.ReadFromJsonAsync<ChatResponseDto>();
        }
        return null;
    }

    public async Task<List<QuizQuestion>?> GenerateQuizAsync(ChatRequestDto request)
    {
        try
        {
            var response = await _http.PostAsJsonAsync("api/quiz/generate", request);

            if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized)
            {
                OnUnauthorized?.Invoke();
                return null;
            }

            if (response.IsSuccessStatusCode)
            {
                return await response.Content.ReadFromJsonAsync<List<QuizQuestion>>();
            }
            Console.WriteLine($"[ApiService] Quiz generation failed with status: {response.StatusCode}");
            return null;
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Quiz generation error: {ex.Message}");
            return null;
        }
    }

    public async Task<StudentProfileDto?> RegisterAsync(StudentProfileDto profile)
    {
        var response = await _http.PostAsJsonAsync("api/auth/register", profile);
        if (response.IsSuccessStatusCode)
        {
            return await response.Content.ReadFromJsonAsync<StudentProfileDto>();
        }
        return null;
    }

    public async Task<StudentProfileDto?> LoginAsync(AuthRequestDto request)
    {
        try 
        {
            Console.WriteLine($"[ApiService] Attempting login for {request.Email} at {_http.BaseAddress}...");
            var response = await _http.PostAsJsonAsync("api/auth/login", request);
            
            if (response.IsSuccessStatusCode)
            {
                Console.WriteLine("[ApiService] Login successful.");
                return await response.Content.ReadFromJsonAsync<StudentProfileDto>();
            }
            
            Console.WriteLine($"[ApiService] Login failed with status: {response.StatusCode}");
            var errorBody = await response.Content.ReadAsStringAsync();
            Console.WriteLine($"[ApiService] Error body: {errorBody}");
            return null;
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] CRITICAL: Login exception: {ex}");
            throw; // Re-throw to be caught by Login.razor
        }
    }

    public async Task<string> TranslateAsync(string text, string targetLanguage)
    {
        try
        {
            var response = await _http.PostAsJsonAsync("api/translate", new { text, targetLanguage });
            if (response.IsSuccessStatusCode)
            {
                var result = await response.Content.ReadFromJsonAsync<System.Collections.Generic.Dictionary<string, string>>();
                return result?.GetValueOrDefault("translatedText") ?? text;
            }
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Translation Error: {ex.Message}");
        }
        return text;
    }

    public async Task<string?> GetTtsAudioUrlAsync(string text, string language)
    {
        try
        {
            var response = await _http.PostAsJsonAsync("api/tts", new { text, language });
            if (response.IsSuccessStatusCode)
            {
                var result = await response.Content.ReadFromJsonAsync<System.Collections.Generic.Dictionary<string, string>>();
                return result?.GetValueOrDefault("audioUrl");
            }
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] TTS Error: {ex.Message}");
        }
        return null;
    }

    public async Task SubmitFeedbackAsync(FeedbackRequestDto request)
    {
        try
        {
            await _http.PostAsJsonAsync("api/tutor/feedback", request);
        }
        catch (Exception ex)
        {
            Console.WriteLine($"[ApiService] Feedback Submission Error: {ex.Message}");
        }
    }
}
